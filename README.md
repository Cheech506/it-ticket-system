# IT Ticket System

Corey Cicci · INCS-445 · Option B

I built a small IT ticket system with Python and PostgreSQL. Employees submit tickets, technicians add internal notes, and managers can review both. I used two Python functions to add and search records. PostgreSQL controls what each account can access.

## 1. Set up Python

Use Git, Docker Desktop, and Python 3.13 or newer. The commands below use zsh on macOS and PostgreSQL 17 in Docker.

```sh
git clone https://github.com/Cheech506/it-ticket-system.git
cd it-ticket-system
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 2. Set up a fresh database

If you already have the project database, use `docker start it-ticket-system` if it is stopped and go to step 3. Run the setup below once for a fresh installation.

```zsh
read -s 'TICKET_SETUP_PASSWORD?Choose a database setup password: '
echo
POSTGRES_PASSWORD="$TICKET_SETUP_PASSWORD" docker run -d \
  --name it-ticket-system \
  -e POSTGRES_USER=ticket_setup \
  -e POSTGRES_DB=it_ticket_policy \
  -e POSTGRES_PASSWORD \
  -p 127.0.0.1:5433:5432 \
  -v it-ticket-system-data:/var/lib/postgresql/data \
  postgres:17-bookworm
unset TICKET_SETUP_PASSWORD
```

Run this check until it says `accepting connections`.

```sh
docker exec it-ticket-system pg_isready -h 127.0.0.1 -U ticket_setup -d it_ticket_policy
```

Load the tables, roles, sample data, and permissions.

```sh
docker cp database/. it-ticket-system:/tmp/ticket-sql
docker exec it-ticket-system psql -X -U ticket_setup -d it_ticket_policy \
  -v ON_ERROR_STOP=1 --single-transaction \
  -f /tmp/ticket-sql/schema.sql \
  -f /tmp/ticket-sql/roles.sql \
  -f /tmp/ticket-sql/seed.sql \
  -f /tmp/ticket-sql/permissions.sql
```

Open PostgreSQL as the setup account.

```sh
docker exec -it it-ticket-system psql -X -U ticket_setup -d it_ticket_policy
```

Set a different password for each role. PostgreSQL asks for each password twice.

```text
\password ticket_employee
\password ticket_technician
\password ticket_manager
\q
```

## 3. Set up the connection

Make a private settings file on a fresh checkout with `cp .env.example .env`. The example already has host `127.0.0.1`, port `5433`, and database `it_ticket_policy`. Set `DB_USER` and `DB_PASSWORD` to the matching account and password. Keep `.env` out of Git.

Run these two commands for each role. `check_db.py` shows the account and database. The second command opens the Python prompt with the functions loaded.

```sh
python check_db.py
python -i db_tools.py
```

## 4. Run the demo

Enter the calls one at a time at the Python prompt. After each role, type `exit()`, change the account and password in `.env` privately, and repeat the two commands above.

**Employee (`ticket_employee`).** Add a ticket and find it. The internal note search should show `permission denied`.

```python
add_record("tickets", {"title": "Monitor demo", "description": "Screen stays black", "created_by": 1})
search_records("tickets", "title", "Monitor demo")
search_records("ticket_notes", "id", 1)
```

**Technician (`ticket_technician`).** Add a note to the sample printer ticket and find it. Creating a ticket should be denied.

```python
add_record("ticket_notes", {"ticket_id": 1, "author_id": 2, "note_text": "Technician demo"})
search_records("ticket_notes", "note_text", "Technician demo")
add_record("tickets", {"title": "Denied demo", "description": "Permission test", "created_by": 2})
```

**Manager (`ticket_manager`).** Find the technician’s note. Adding a note should be denied.

```python
search_records("ticket_notes", "note_text", "Technician demo")
add_record("ticket_notes", {"ticket_id": 1, "author_id": 3, "note_text": "Permission test"})
```

The IDs in these commands come from the sample data. Repeating the demo can leave more than one match for the same title or note. The Python code checks table and column names against an approved list and sends values separately as query parameters.

## GitHub Actions

The **Database setup check** workflow starts a temporary PostgreSQL database and runs the four SQL setup files. It uses the `DB_PASSWORD` repository secret. For a new copy of the repo, add that secret under **Settings → Secrets and variables → Actions**.

## References

- Psycopg [query parameters](https://www.psycopg.org/psycopg3/docs/basic/params.html) and [SQL identifiers](https://www.psycopg.org/psycopg3/docs/api/sql.html)
- PostgreSQL [`psql` commands](https://www.postgresql.org/docs/17/app-psql.html) and the [PostgreSQL Docker image](https://hub.docker.com/_/postgres)
- GitHub Actions [PostgreSQL service example](https://docs.github.com/en/actions/tutorials/use-containerized-services/create-postgresql-service-containers)
- Original Flask starter reference [Flask quickstart](https://flask.palletsprojects.com/en/stable/quickstart/). The original Bootstrap license is in `static/vendor`.
