from flask import Flask

app = Flask(__name__)


# Task 1: Basic Flask routes
@app.route("/")
def home():
    return "Welcome to the homepage!"


@app.route("/contact")
def contact():
    return "Contact us at support@example.com"


@app.route("/help")
def help_page():
    return "This is the help page. How can we support you?"


# Task 2: Dynamic URL variable
@app.route("/square/<int:number>")
def square(number):
    result = number ** 2
    return f"The square of {number} is {result}"


# Task 3: Return server status as JSON
@app.route("/api/status")
def api_status():
    return {
        "status": "active",
        "uptime": "24h",
        "version": 1.0
    }


# Task 4: Add two numbers from the URL
@app.route("/add/<int:num1>/<int:num2>")
def add_numbers(num1, num2):
    total = num1 + num2
    return f"{num1} + {num2} = {total}"


if __name__ == "__main__":
    app.run(debug=True)
