"""First learning step: serve one page with Flask and an HTML template."""

from flask import Flask, render_template

# __name__ tells Flask where to find this project's templates and static files.
app = Flask(__name__)


# A GET request to / runs this Python function.
@app.get("/")
def index():
    # Flask renders the HTML template and sends the resulting page to the browser.
    return render_template("index.html", page_title="IT Help Desk")


# This starts the local development server when you run: python app.py
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
