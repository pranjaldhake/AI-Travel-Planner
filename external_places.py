
import json
import sqlite3
from urllib.request import Request, urlopen
from urllib.parse import urlencode

CACHE_DB = "osm_cache.db"

USER_AGENT = (
    "VoyageAI/1.0 "
    "(https://github.com/pranjaldhake/AI-Travel-Planner)"
)



def get_cached_places(destination):

    with sqlite3.connect(CACHE_DB) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS place_cache (
                destination TEXT PRIMARY KEY,
                data TEXT NOT NULL
            )
        """)

        row = conn.execute(
            "SELECT data FROM place_cache WHERE destination = ?",
            (destination.lower(),)
        ).fetchone()

    if row:
        cached_data = json.loads(row[0])

        # Reuse only successful results containing places
        if (
            cached_data.get("status") == "success"
            and cached_data.get("recommendations")
        ):
            return cached_data

    # Retry API when cache is empty or unsuccessful
    return None



def save_cached_places(destination, data):

    with sqlite3.connect(CACHE_DB) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS place_cache (
                destination TEXT PRIMARY KEY,
                data TEXT NOT NULL
            )
        """)

        conn.execute("""
            INSERT OR REPLACE INTO place_cache
            (destination, data)
            VALUES (?, ?)
        """, (destination.lower(), json.dumps(data)))


def get_category(tags):

    if tags.get("natural") == "waterfall":
        return "Nature"

    if tags.get("natural") == "beach":
        return "Beaches"

    if tags.get("tourism") == "viewpoint":
        return "Nature"

    if tags.get("historic") or tags.get("tourism") == "museum":
        return "History"

    if tags.get("sport") or tags.get("leisure") == "sports_centre":
        return "Adventure"

    return "Attraction"



def find_external_places(destination):

    destination = destination.strip()

    if not destination:
        return {"status": "error", "recommendations": []}

    cached = get_cached_places(destination)

    if cached is not None:
        return cached

    try:
        # Step 1: Find destination coordinates
        params = urlencode({
            "q": destination,
            "format": "jsonv2",
            "limit": 1
        })

        geocode_url = (
            "https://nominatim.openstreetmap.org/search?"
            + params
        )

        request = Request(
            geocode_url,
            headers={"User-Agent": USER_AGENT}
        )

        with urlopen(request, timeout=15) as response:
            locations = json.loads(response.read().decode())

        if not locations:
            return {
                "status": "not_found",
                "recommendations": []
            }

        latitude = float(locations[0]["lat"])
        longitude = float(locations[0]["lon"])
        print("GEOCODED LOCATION:", locations[0].get("display_name"))

        # Step 2: Search nearby tourist places
        query = f"""
            [out:json][timeout:25];
            (
            nwr(around:25000,{latitude},{longitude})["tourism"];

            nwr(around:25000,{latitude},{longitude})["natural"];

            nwr(around:25000,{latitude},{longitude})["historic"];
            );
            out center tags;
            """

        # Step 3: Try multiple Overpass servers
        overpass_servers = [
            "https://ovp.dresel.systems/api-as/interpreter",
            "https://overpass.private.coffee/api/interpreter",
            "https://overpass-api.de/api/interpreter"
        ]

        data = None
        last_error = None

        for server in overpass_servers:

            try:
                print("Trying server:", server)

                request = Request(
                    server,
                    data=urlencode({"data": query}).encode(),
                    headers={
                        "User-Agent": USER_AGENT,
                        "Content-Type": "application/x-www-form-urlencoded"
                    }
                )

                with urlopen(request, timeout=40) as response:
                    data = json.loads(response.read().decode())

                print("Server connected successfully!")
                break

            except Exception as error:
                print("Server failed:", error)
                last_error = error

        if data is None:
            raise last_error or Exception("All Overpass servers failed.")

        # Step 4: Format tourist places
        recommendations = []
        print("OVERPASS ELEMENTS FOUND:", len(data.get("elements", [])))
        seen_names = set()

        for element in data.get("elements", []):

            tags = element.get("tags", {})
            name = tags.get("name")

            if not name or name.lower() in seen_names:
                continue

            seen_names.add(name.lower())

            recommendations.append({
                "name": name,
                "category": get_category(tags),
                "description": tags.get(
                    "description",
                    "Tourist attraction listed on OpenStreetMap."
                ),
                "tags": tags
            })

            if len(recommendations) >= 20:
                break

        result = {
            "status": "success" if recommendations else "empty",
            "recommendations": recommendations,
            "source": "OpenStreetMap"
        }

        save_cached_places(destination, result)

        return result

    except Exception as error:

        print("External data error:", error)

        return {
            "status": "error",
            "recommendations": []
        }
