# IT Ticket System — Option B

Corey Cicci — INCS-445, Security Policies and Implementations.

This project uses Python and local PostgreSQL. `add_record(table, data)` adds a
record. `search_records(table, column, value)` returns matching IDs and searched
values. Names are checked against an allow-list and input values are parameterized.
PostgreSQL enforces permissions. The earlier Flask welcome page is not used for
Option B; there is no application login or web interface to finish.

## Requirements and Python setup

Use Python 3.13 or newer, Docker Desktop, and Git. Local checks passed with
Python 3.15.2 and PostgreSQL 17. The instructor needs access to the private repo.

```sh
git clone https://github.com/Cheech506/it-ticket-system.git
cd it-ticket-system
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` pins the dependencies. Flask-related libraries remain from
the original starter, but PostgreSQL handles account authentication for Option B.

## Fresh database setup

**Skip this section if your existing ticket database already works.** These SQL
scripts create an empty installation; they are not reset or migration commands.
The following password prompt uses macOS zsh. For a second installation, choose
a different container name, volume name and host port to protect existing data.

```sh
TICKET_CONTAINER=it-ticket-system
TICKET_VOLUME=it-ticket-system-data
TICKET_PORT=5433
```

Enter a setup password privately:

```zsh
read -s "TICKET_SETUP_PASSWORD?Choose a database setup password: "
echo
export POSTGRES_PASSWORD="$TICKET_SETUP_PASSWORD"
```

```sh
docker run -d --name "$TICKET_CONTAINER" \
  -e POSTGRES_USER=ticket_setup \
  -e POSTGRES_DB=it_ticket_policy \
  -e POSTGRES_PASSWORD \
  -p "127.0.0.1:$TICKET_PORT:5432" \
  -v "$TICKET_VOLUME:/var/lib/postgresql/data" \
  postgres:17-bookworm
unset POSTGRES_PASSWORD TICKET_SETUP_PASSWORD
```

Wait a few seconds and repeat this check until it says `accepting connections`:

```sh
docker exec "$TICKET_CONTAINER" pg_isready -h 127.0.0.1 -U ticket_setup -d it_ticket_policy
```

Run the existing SQL files in order. They create three tables, three limited
accounts, five fictional sample records and permissions. A failed statement
stops the transaction.

```sh
docker cp database/. "$TICKET_CONTAINER":/tmp/ticket-sql
docker exec "$TICKET_CONTAINER" psql -X -U ticket_setup -d it_ticket_policy \
  -v ON_ERROR_STOP=1 --single-transaction \
  -f /tmp/ticket-sql/schema.sql \
  -f /tmp/ticket-sql/roles.sql \
  -f /tmp/ticket-sql/seed.sql \
  -f /tmp/ticket-sql/permissions.sql
```

Set distinct passwords through the interactive setup console:

```sh
docker exec -it "$TICKET_CONTAINER" psql -X -U ticket_setup -d it_ticket_policy
```

Enter these commands one at a time, supplying each password twice when prompted:

```text
\password ticket_employee
\password ticket_technician
\password ticket_manager
\q
```

Keep the passwords privately. Do not put them in the SQL files or Git. The local
setup console inside this Docker container is for the administrator; Python
connects over TCP using a limited account and its matching password.

## Private configuration

For a new checkout only, copy the placeholder file:

```sh
cp .env.example .env
```

Edit `.env` privately. Use DB_HOST=127.0.0.1, DB_PORT=5433 (or your chosen host
port), DB_NAME=it_ticket_policy, and a matching DB_USER/DB_PASSWORD pair. Keep
passwords quoted as needed. Leave `.env.example` with its placeholder password.
Do not overwrite an already working `.env` just to repeat these instructions.

```sh
python check_db.py
git check-ignore .env
```

The first command shows the connected account/database; the second should print
`.env`. Missing connection settings fail clearly. Existing process environment
variables take priority over values loaded from the private file.

## Permissions and demonstration

| Account | Allowed | Denied |
| --- | --- | --- |
| ticket_employee | Read tickets; insert ticket title, description, created_by; read basic user names/IDs | Read internal notes or staff email |
| ticket_technician | Read tickets and basic user names/IDs; read and insert internal notes | Insert tickets or read staff email |
| ticket_manager | Read all three tables | Insert tickets or notes |

No routine account owns the tables or has UPDATE/DELETE grants. All three are
non-superusers without database/role creation privileges. `ticket_setup` is only
for setup. `users.role` is descriptive data, not a permission grant. Tickets are
shared; there is no owner-only visibility, approval workflow or individual author
verification in this version.

To demonstrate a role, set its matching username/password in `.env` privately,
close that file, run `python check_db.py`, then open the Python prompt:

```sh
python -i db_tools.py
```

For the employee:

```python
add_record("tickets", {"title": "Monitor demo", "description": "Fictional monitor issue", "created_by": 1})
search_records("tickets", "title", "Monitor demo")
search_records("ticket_notes", "id", 1)
```

The first two calls should succeed. The final call should report permission
denied. That denial is the expected security result.

Exit Python with `exit()`, change `.env` privately to the technician's matching
credentials, and reopen Python. Test:

```python
add_record("ticket_notes", {"ticket_id": 1, "author_id": 2, "note_text": "Technician demo"})
search_records("ticket_notes", "note_text", "Technician demo")
add_record("tickets", {"title": "Denied demo", "description": "Must be blocked", "created_by": 2})
```

The note calls succeed; inserting the ticket is denied. Repeat the credential
switch for the manager:

```python
search_records("ticket_notes", "note_text", "Technician demo")
add_record("ticket_notes", {"ticket_id": 1, "author_id": 3, "note_text": "Must be blocked"})
```

The search succeeds and the insertion is denied. IDs 1/2/3 above refer to the
original seed data, which must remain present. `add_record` returns the new ID;
`search_records` returns `(id, searched_value)` tuples. Allowed demo insertions
remain saved and can be searched using a new connection. Repeating a demo can
produce multiple matching fictional rows.

## GitHub workflow and secret scan

The repository is private: https://github.com/Cheech506/it-ticket-system . Share
it with the instructor using the correct GitHub username. Commit and push the
reviewed files to main. A local commit alone does not upload them.

The required repository Actions secret is named `DB_PASSWORD`. It has already
been prepared privately for the temporary workflow database; do not put its value
in a file. To configure it on another repository, use Settings → Secrets and
variables → Actions and choose a strong database password privately.

`.github/workflows/database-check.yml` does only the required setup check: it
starts temporary PostgreSQL using that secret, runs the four existing setup SQL
files, and lists the created tables. It runs on pushes to main or manually through
Actions → Database setup check → Run workflow. It is not application hosting.
The workflow does not set the routine role passwords or replace the live role
checks above. Confirm its actual GitHub run succeeds after the first push.

With Gitleaks installed, scan staged changes and the complete history:

```sh
git diff --cached --no-ext-diff -U0 | gitleaks stdin --redact
gitleaks git . --log-opts="--all" --redact
```

Never commit `.env` or real credentials. To check a fresh installation, use a
fresh clone, fresh virtual environment and separate empty PostgreSQL instance.
Follow the setup instructions and demonstrate all three roles. The previous
clean-install test passed; the existing live installation was left unchanged.

## Sources and AI records

- Psycopg parameters: https://www.psycopg.org/psycopg3/docs/basic/params.html
- SQL identifier handling: https://www.psycopg.org/psycopg3/docs/api/sql.html
- PostgreSQL setup commands: https://www.postgresql.org/docs/17/app-psql.html
- PostgreSQL image: https://hub.docker.com/_/postgres
- GitHub PostgreSQL workflow pattern: https://docs.github.com/en/actions/tutorials/use-containerized-services/create-postgresql-service-containers
- Original Flask starter: https://flask.palletsprojects.com/en/stable/quickstart/

The original Bootstrap CSS and license remain under static/vendor. Retain and
submit the complete unedited AI chats and the student's own reflection as required
by the assignment. This README does not replace those records or authorize AI
uses prohibited by the course. The paper and live explanation are separate.
