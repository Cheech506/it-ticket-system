import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from psycopg import sql

load_dotenv(Path(__file__).with_name(".env"), interpolate=False)

ALLOWED_COLUMNS = {
    "users": [
        "id", "username", "full_name", "email", "role"
    ],
    "tickets": [
        "id", "title", "description", "created_by",
        "assigned_to", "status", "created_at"
    ],
    "ticket_notes": [
        "id", "ticket_id", "author_id",
        "note_text", "created_at"
    ],
}

def validate_target(table, column):
    if table not in ALLOWED_COLUMNS:
        raise ValueError("Table is not allowed.")

    if column not in ALLOWED_COLUMNS[table]:
        raise ValueError("Column is not allowed.")

def get_connection():
    required = (
        "DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"
    )

    missing = [name for name in required if not os.getenv(name)]

    if missing:
        raise ValueError("Missing settings: " + ", ".join(missing))

    return psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=5,
    )

def search_records(table, column, value):
    # Check the table and column here.
    validate_target(table, column)

    with get_connection() as connection:
        with connection.cursor() as cursor:
            query = sql.SQL(
                "SELECT id, {column} FROM {table} WHERE {column} = %s"
            ).format(
                table=sql.Identifier(table),
                column=sql.Identifier(column),
            )

            cursor.execute(query, (value,))
            return cursor.fetchall()

def add_record(table, data):
    if not isinstance(data, dict) or not data:
        raise ValueError("Provide a nonempty dictionary of column values.")

    for column in data:
        validate_target(table, column)

    with get_connection() as connection:
        with connection.cursor() as cursor:
            columns = list(data.keys())
            values = list(data.values())

            column_names = sql.SQL(", ").join(
                sql.Identifier(column) for column in columns
            )

            placeholders = sql.SQL(", ").join(
                sql.Placeholder() for column in columns
            )

            query = sql.SQL(
                "INSERT INTO {table} ({columns}) "
                "VALUES ({placeholders}) RETURNING id"
            ).format(
                table=sql.Identifier(table),
                columns=column_names,
                placeholders=placeholders,
            )

            cursor.execute(query, values)
            return cursor.fetchone()[0]