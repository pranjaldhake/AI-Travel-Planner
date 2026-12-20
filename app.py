
from flask import Flask, render_template, request

from recommendations import get_recommendations
from budget_recovery import calculate_trip_budget, get_budget_recovery_suggestions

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
                recovery_suggestions=recovery_suggestions
    )


if __name__ == "__main__":
    app.run(debug=True)
