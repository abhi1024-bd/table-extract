#!/usr/bin/env python3
"""
extract_schema.py
Loads DATABASE_URL from .env and extracts exact table + column names.
Writes schema.json for inspection.
"""

import json
from sqlalchemy import create_engine, inspect
from dotenv import load_dotenv
import os

def main():
    # Load .env file
    load_dotenv()

    DATABASE_URL = os.getenv("DATABASE_URL")

    if not DATABASE_URL:
        raise SystemExit("❌ ERROR: DATABASE_URL not found in .env file.")

    print(f"🔗 Using DATABASE_URL from .env")

    # Connect using SQLAlchemy
    engine = create_engine(DATABASE_URL)
    inspector = inspect(engine)

    schema = {}

    # Read all PUBLIC schema tables
    for table_name in inspector.get_table_names(schema="public"):
        columns = inspector.get_columns(table_name, schema="public")
        schema[table_name] = []

        for col in columns:
            schema[table_name].append({
                "name": col["name"],
                "type": str(col["type"]),
                "nullable": col.get("nullable", True),
                "default": col.get("default"),
            })

    # Write to JSON file
    with open("schema.json", "w", encoding="utf-8") as f:
        json.dump(schema, f, indent=4)

    print("✅ Schema successfully extracted → schema.json")
    print("📦 Tables found:", ", ".join(schema.keys()))


if __name__ == "__main__":
    main()

