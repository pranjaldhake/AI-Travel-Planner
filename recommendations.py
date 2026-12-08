
from destinations import destinations


def get_recommendations(destination, travel_style):

    destination = destination.strip().lower()
    travel_style = travel_style.strip().lower()

    # Check whether destination exists
    places = destinations.get(destination)

    if not places:
        return {
            "status": "not_found",
            "message": "Destination is not available in our local database.",
            "recommendations": []
        }

    # Calculate matching score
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

    # Sort places by matching score
    results.sort(key=lambda x: x["score"], reverse=True)

    return {
        "status": "success",
        "message": "Personalized recommendations generated successfully.",
        "recommendations": results
    }
