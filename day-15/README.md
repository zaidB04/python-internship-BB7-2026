# Day 15 - Introduction to Flask

## Task 1: Web server and Flask routing

A web server receives requests from a browser or another client and sends back a response, such as a web page or data.

In Flask, `@app.route("/")` connects the homepage URL to a Python function. When a visitor opens that URL, Flask runs the function and returns its response.

## Routes included

| URL | Expected response |
|---|---|
| `/` | Welcome to the homepage! |
| `/contact` | Contact us at support@example.com |
| `/help` | This is the help page. How can we support you? |
| `/square/5` | The square of 5 is 25 |
| `/api/status` | JSON with status, uptime and version |
| `/add/10/20` | 10 + 20 = 30 |

## Run the application

1. Install dependencies: `pip install -r requirements.txt`
2. Start the server: `python app.py`
3. Open `http://127.0.0.1:5000/` in your browser.
4. Test the other routes using the URLs listed above.

The `/api/status` route returns a Python dictionary. Flask automatically converts it to a JSON response.

Note: These files have been added to GitHub. Run the application locally when a computer is available to verify the routes in a browser.
