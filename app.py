
from flask import Flask, render_template, request

from recommendations import get_recommendations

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
    travel_style = request.form.get("travelStyle", "")

    # Get selected travel preferences
    preferences = request.form.getlist("preferences")

    print("SELECTED PREFERENCES:", preferences)

    # Generate personalized recommendations
    result = get_recommendations(destination, travel_style,preferences)
    print("RECOMMENDATION RESULT:", result)
    print("AI SUGGESTIONS RECEIVED:", result.get("ai_suggestions"))

    return render_template(
        "result.html",
        destination=destination,
        budget=budget,
        days=days,
        travel_style=travel_style,
        preferences=preferences,
        result=result
    )


if __name__ == "__main__":
    app.run(debug=True)
