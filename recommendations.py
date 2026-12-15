
from destinations import destinations
from external_places import find_external_places


# Keywords used to match places with user preferences
PREFERENCE_KEYWORDS = {
    "photography": [
        "view", "viewpoint", "scenic", "landscape",
        "mountain", "lake", "waterfall", "beach",
        "garden", "valley"
    ],

    "trekking": [
        "trek", "trekking", "trail", "peak",
        "mountain", "hill", "valley", "summit"
    ],

    "wildlife": [
        "wildlife", "sanctuary", "national park",
        "zoo", "bird", "forest", "animal", "reserve"
    ],

    "water activities": [
        "water", "beach", "river", "lake",
        "rafting", "kayaking", "diving", "surfing"
    ],

    "sightseeing": [
        "fort", "museum", "palace", "temple",
        "monument", "viewpoint", "landmark", "historic"
    ],

    "peaceful places": [
        "peaceful", "quiet", "serene", "garden",
        "lake", "nature", "relaxation", "calm"
    ]
}


def get_recommendations(destination, travel_style, preferences=None):

    destination = destination.strip().lower()
    travel_style = travel_style.strip().lower()
    preferences = preferences or []

    # Step 1: Check local database
    places = destinations.get(destination)

    source = "Local Database"

    # Step 2: Fetch external data if destination is not available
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

    # Step 3: Filter by selected travel style
    results = []

    for place in places:

        category = place["category"].strip().lower()

        if category != travel_style:
            continue

        # Step 4: Calculate preference matching score
        score = 0

        place_text = (
            place["name"] + " " + place["description"]
        ).lower()

        matched_preferences = []

        for preference in preferences:

            keywords = PREFERENCE_KEYWORDS.get(
                preference.strip().lower(), []
            )

            if any(keyword in place_text for keyword in keywords):
                score += 10
                matched_preferences.append(preference)

        results.append({
            "name": place["name"],
            "category": place["category"],
            "description": place["description"],
            "score": score,
            "matched_preferences": matched_preferences
        })

    # Step 5: Show best matching places first
    results.sort(key=lambda x: x["score"], reverse=True)

    return {
        "status": "success" if results else "empty",
        "message": "Personalized recommendations generated successfully.",
        "source": source,
        "recommendations": results
    }
