from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to Day 16 - Jinja2 Templates!"


@app.route("/profile")
def profile():
    name = "Zaid"
    age = 21
    favorite_languages = ["Python", "Java", "JavaScript"]

    return render_template(
        "profile.html",
        name=name,
        age=age,
        languages=favorite_languages
    )


if __name__ == "__main__":
    app.run(debug=True)
