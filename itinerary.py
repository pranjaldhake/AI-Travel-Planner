
def generate_itinerary(recommendations, days):

    days = int(days)

    if days <= 0:
        return []

    itinerary = []

    # Copy recommendation list
    places = recommendations.copy()

    for day in range(1, days + 1):

        day_places = []

        if places:
            place = places.pop(0)

            day_places.append({
                "name": place["name"],
                "category": place["category"],
                "description": place["description"]
            })

        itinerary.append({
            "day": day,
            "activities": day_places
        })

    return itinerary

def replace_activity(itinerary, day_number, new_place):

    for day_plan in itinerary:

        if day_plan["day"] == int(day_number):

            day_plan["activities"] = [{
                "name": new_place["name"],
                "category": new_place["category"],
                "description": new_place["description"]
            }]

            return itinerary

    return itinerary