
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

    # Step 3: Calculate recommendation scores
    results = []

    for place in places:

        score = 0

        if place["category"].lower() == travel_style:
            score += 10

        results.append({
            "name": place["name"],
            "category": place["category"],
            "description": place["description"],
            "score": score
        })

    # Step 4: Sort by matching score
    results.sort(key=lambda x: x["score"], reverse=True)

    return {
        "status": "success",
        "message": "Personalized recommendations generated successfully.",
        "source": source,
        "recommendations": results
    }
