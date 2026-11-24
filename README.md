# IT Ticket System Learning Starter

This is the first step of a small IT ticket application: a Python/Flask server
serving an HTML page with Bootstrap and a small custom stylesheet.

This starter has one public GET route. It does not yet connect to PostgreSQL,
store tickets, create accounts, authenticate users, or enforce permissions.
Those are separate learning steps still required by the final assignment.

## Start on macOS or Linux

Prerequisites: Python 3.9 or newer, with pip and venv available.
Use a supported Python release on your computer. PostgreSQL is not needed for
this first step. The first dependency installation needs internet access.

Open Terminal inside this project folder, then run these commands in order:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:5001** in your browser. You should see the IT Help Desk
welcome page and the message "Ticket features are coming next."

Keep the terminal running while you use the page. Press **Control+C** to stop
the server. After editing Python, stop and start it again, then refresh the
browser. Debug mode is off in this starter.

To run it again later:

```sh
source .venv/bin/activate
python app.py
```

The server binds only to your computer's loopback address. It is a local
development server. Bootstrap's CSS is included locally, so the page does not
need an internet connection after Python packages are installed.

## Start on Windows PowerShell

Open PowerShell inside the project folder:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Then open the same browser address shown above. These commands do not require
activating the virtual environment or changing PowerShell's execution policy.

## Python libraries prepared for later steps

The project environment now includes these libraries. Their installation does
not implement authentication, authorization, or database access.

| Library | Planned use |
| --- | --- |
| Flask | Routes and HTML templates. |
| Flask-Login | Standard login-session management. |
| psycopg | PostgreSQL access with parameterized queries. |
| argon2-cffi | Password hashing and verification. |
| python-dotenv | Load local environment settings when we add configuration. |

Keep actual database passwords and session secrets out of source files and Git.
The database and role design are still to be completed and tested.

## What happens when you open the page

1. Your browser sends a GET request to `/` on the Flask server.
2. Flask matches that request to `@app.get("/")` in `app.py`.
3. The `index()` function asks Flask to render `templates/index.html`.
4. That template extends `base.html`, filling its `content` block.
5. Flask sends the resulting HTML to your browser.
6. The browser requests Bootstrap and our CSS from the `static` folder.

`{{ ... }}` inserts a template value. `{% ... %}` controls template structure.
Flask uses Jinja to process these expressions before the browser receives HTML.
Jinja automatically escapes values in these HTML templates; keep that behavior
when adding data later.

## Files to read first

| File | Purpose |
| --- | --- |
| `app.py` | Imports Flask, creates the app, defines one route, starts the server. |
| `templates/base.html` | Shared HTML structure, navigation, and stylesheets. |
| `templates/index.html` | Content for the welcome page. |
| `static/css/styles.css` | Small visual changes on top of Bootstrap. |
| `static/vendor/bootstrap.min.css` | Unmodified third-party Bootstrap CSS. |
| `requirements.txt` | Pins the direct Python dependency for this starter. |
| `.gitignore` | Excludes local environments, credentials, and generated files. |

## Small exercises

1. Change the welcome heading in `templates/index.html`, then refresh the page.
2. Change the background color in `static/css/styles.css`, then refresh.
3. Explain why `@app.get("/")` and `url_for('index')` refer to the same page.
4. Explain what would happen if `index.html` did not extend `base.html`.

## Next learning steps

- Decide the employee, technician, and manager permissions, including restricted
  information and a sensitive action requiring separate roles.
- Design the related tables and create plain SQL setup scripts.
- Configure PostgreSQL accounts with limited privileges using environment-based
  credentials. Missing required settings must produce a clear startup error.
- Add standard library-based authentication, password handling, and role checks.
- Add ticket input/output features with parameterized queries and validation.
- Collect security test evidence and verify fresh-clone setup instructions.

## Sources and AI use

This minimal learning scaffold was prepared with OpenAI Codex. Retain the full
conversation and disclose assistance as required by the assignment. Read and
understand the starter before adapting it. It is not a complete final project.

Patterns consulted:

- Flask Quickstart: https://flask.palletsprojects.com/en/stable/quickstart/
- Flask Installation: https://flask.palletsprojects.com/en/stable/installation/
- Jinja template inheritance: https://jinja.palletsprojects.com/en/stable/templates/#template-inheritance
- Bootstrap setup: https://getbootstrap.com/docs/5.3/getting-started/introduction/

Bootstrap 5.3.9 CSS is distributed unchanged from the official CDN link in its
documentation. Copyright The Bootstrap Authors. MIT license:
https://github.com/twbs/bootstrap/blob/v5.3.9/LICENSE

The application source was written for this starter. No WeekFlow code or
configuration was copied into it; the request/route/data concepts transfer from
WeekFlow, while this small route uses Flask instead of FastAPI.
