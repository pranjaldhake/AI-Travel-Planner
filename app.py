
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    destination = request.form.get("destination")
    budget = request.form.get("budget")
    days = request.form.get("days")
    travel_style = request.form.get("travelStyle")

    return f"""
    <h1>Your VoyageAI Trip Details</h1>
    <p>Destination: {destination}</p>
    <p>Budget: ₹{budget}</p>
    <p>Duration: {days} days</p>
    <p>Travel Style: {travel_style}</p>
    <a href="/">Go Back</a>
    """
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

if __name__ == "__main__":
    app.run(debug=True)
