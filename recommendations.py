
from destinations import destinations
from external_places import find_external_places


def get_recommendations(destination, travel_style):

    destination = destination.strip().lower()
    travel_style = travel_style.strip().lower()

    # Step 1: Check local database
    places = destinations.get(destination)

    source = "Local Database"

    # Step 2: If destination is not found, use external data
    if not places:

        external_result = find_external_places(destination)

        if external_result["status"] != "success":
            return {
                "status": external_result["status"],
                "message": "Could not find tourist places for this destination.",
                "recommendations": []
            }

        places = external_result["recommendations"]
        source = external_result.get("source", "External Data")

    # Step 3: Filter places by selected travel style
    results = []

    for place in places:

        if place["category"].strip().lower() != travel_style:
            continue

        results.append({
            "name": place["name"],
            "category": place["category"],
            "description": place["description"],
            "score": 10
        })

    # Step 4: Sort recommendations
    results.sort(key=lambda x: x["score"], reverse=True)

    return {
        "status": "success" if results else "empty",
        "message": "Personalized recommendations generated successfully." if results else "No places found for this travel style.",
        "source": source,
        "recommendations": results
    }
