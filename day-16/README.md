# Day 16 - Jinja2 Templates

## Task 1: Why use HTML templates?

HTML templates keep the page structure separate from Python application logic. This makes the code easier to read, maintain, and reuse than building long HTML strings inside Python functions.

In Jinja2, `{{ variable }}` displays a value in the HTML page, while `{% statement %}` runs template logic such as conditions and loops.

## Task 2 and 3: Profile Dashboard

The Flask route `/profile` sends a name, age, and a list of three favorite programming languages to `templates/profile.html`.

The template:
- Displays the profile name and age.
- Uses an `if/else` condition to show voting eligibility.
- Uses a `for` loop to display the programming languages.

## Run the application

1. Install packages: `pip install -r requirements.txt`
2. Run: `python app.py`
3. Open: `http://127.0.0.1:5000/profile`

The sample profile data is defined in `app.py`. Change the name, age, or languages there to try different values.

Note: Files have been committed to GitHub. Browser testing still needs to be done locally when a computer is available.
