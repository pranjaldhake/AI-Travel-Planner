
from flask import Flask, render_template, request

from recommendations import get_recommendations
from budget_recovery import calculate_trip_budget, get_budget_recovery_suggestions
from itinerary import generate_itinerary, replace_activity
from packing_assistant import generate_packing_list

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")



@app.route("/generate", methods=["POST"])
def generate():

    destination = request.form.get("destination", "")
    budget = request.form.get("budget", "")
    days = request.form.get("days", "")
    travellers = request.form.get("travellers", "1")
    travel_style = request.form.get("travelStyle", "")

    # Get selected travel preferences
    preferences = request.form.getlist("preferences")

    print("SELECTED PREFERENCES:", preferences)

    budget_result = calculate_trip_budget(
    budget,
    travellers,
    days
)

    print("BUDGET RESULT:", budget_result)

    recovery_suggestions = get_budget_recovery_suggestions(
    budget_result
)

    print("RECOVERY SUGGESTIONS:", recovery_suggestions)

    # Generate personalized recommendations
    result = get_recommendations(destination, travel_style,preferences)
    print("RECOMMENDATION RESULT:", result)
    print("AI SUGGESTIONS RECEIVED:", result.get("ai_suggestions"))

    itinerary = generate_itinerary(
        result.get("recommendations", []),
        days
    )

    print("GENERATED ITINERARY:", itinerary)

        # Generate smart packing suggestions
    packing_list = generate_packing_list(
        destination,
        days,
        travel_style,
        preferences
    )

    print("GENERATED PACKING LIST:", packing_list)

    return render_template(
        "result.html",
                destination=destination,
                budget=budget,
                days=days,
                travellers=travellers,
                travel_style=travel_style,
                preferences=preferences,
                result=result,
                budget_result=budget_result,
                recovery_suggestions=recovery_suggestions,
                itinerary=itinerary,
                packing_list= packing_list
    )

@app.route("/replace-activity", methods=["POST"])
def replace_itinerary_activity():

    day_number = request.form.get("day_number", type=int)
    new_place_name = request.form.get("new_place", "").strip()
    destination = request.form.get("destination", "")
    budget = request.form.get("budget", "")
    days = request.form.get("days", "")
    travellers = request.form.get("travellers", "1")
    travel_style = request.form.get("travel_style", "")
    preferences = request.form.getlist("preferences")

    # Generate recommendations again
    result = get_recommendations(
        destination,
        travel_style,
        preferences
    )

    recommendations = result.get("recommendations", [])
    ai_suggestions = result.get("ai_suggestions", [])

    # Combine personalized and AI suggested places
    all_places = recommendations + ai_suggestions

    # Generate original itinerary
    itinerary = generate_itinerary(recommendations, days)

    # Find selected alternative
    new_place = next(
        (
            place for place in all_places
            if place["name"] == new_place_name
        ),
        None
    )

    if new_place and day_number:
        itinerary = replace_activity(
            itinerary,
            day_number,
            new_place
        )

    budget_result = calculate_trip_budget(
        budget,
        travellers,
        days
    )

    recovery_suggestions = get_budget_recovery_suggestions(
        budget_result
    )

    return render_template(
        "result.html",
        destination=destination,
        budget=budget,
        days=days,
        travellers=travellers,
        travel_style=travel_style,
        preferences=preferences,
        result=result,
        budget_result=budget_result,
        recovery_suggestions=recovery_suggestions,
        itinerary=itinerary,
        packing_list=packing_list
    )

if __name__ == "__main__":
    app.run(debug=True)
