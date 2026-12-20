
def calculate_trip_budget(total_budget, travellers, days):

    total_budget = float(total_budget)
    travellers = int(travellers)
    days = int(days)

    if total_budget <= 0 or travellers <= 0 or days <= 0:
        return {
            "status": "error",
            "message": "Invalid budget, traveller count or days."
        }

    per_person_budget = total_budget / travellers

    # Estimated expenses per person per day
    accommodation = 1000 * days
    food = 500 * days
    transportation = 1500
    activities = 1000 * days

    estimated_total = (
        accommodation +
        food +
        transportation +
        activities
    )

    estimated_per_person = estimated_total
    estimated_group_cost = estimated_total * travellers

    remaining_budget = total_budget - estimated_group_cost

    return {
        "status": "success",
        "total_budget": round(total_budget, 2),
        "travellers": travellers,
        "per_person_budget": round(per_person_budget, 2),
        "accommodation": accommodation,
        "food": food,
        "transportation": transportation,
        "activities": activities,
        "estimated_total": estimated_group_cost,
        "estimated_per_person": estimated_per_person,
        "remaining_budget": round(remaining_budget, 2)
    }


def get_budget_recovery_suggestions(budget_result):

    if budget_result["status"] != "success":
        return []

    suggestions = []

    if budget_result["remaining_budget"] >= 0:
        suggestions.append(
            "Your trip is within budget. Keep some money for emergencies."
        )
        return suggestions

    if budget_result["accommodation"] > 0:
        suggestions.append(
            "Choose budget hotels, hostels or homestays to reduce accommodation costs."
        )

    if budget_result["food"] > 0:
        suggestions.append(
            "Try local restaurants and affordable food options."
        )

    if budget_result["transportation"] > 0:
        suggestions.append(
            "Use public transport or shared rides instead of private taxis."
        )

    if budget_result["activities"] > 0:
        suggestions.append(
            "Prefer free attractions and low-cost activities."
        )

    suggestions.append(
        "Consider reducing your trip duration to save money."
    )

    return suggestions
