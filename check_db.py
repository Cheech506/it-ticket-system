import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"), interpolate=False)

required = ("DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD")

missing = [name for name in required if not os.getenv(name)]

if missing:
    raise SystemExit("Missing settings: " + ", ".join(missing))

try:
    with psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=5,
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT current_user, current_database()")
            account, database = cursor.fetchone()

            print("Connected as:", account)
            print("Database:", database)

except psycopg.Error:
    raise SystemExit(
        "Database connection failed. Check Docker and your .env settings."
    ) from None