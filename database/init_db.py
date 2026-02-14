#!/usr/bin/env python3
"""
Database Initialization Script
Initializes the SQLite database with the schema defined in schema.sql
"""

import sqlite3
import os
import sys
from pathlib import Path


def init_database(db_path="app.db", schema_path="schema.sql", seed_path="seed.sql"):
    """
    Initialize the database with schema and optional seed data.

    Args:
        db_path: Path to the SQLite database file
        schema_path: Path to the schema SQL file
        seed_path: Path to the seed data SQL file (optional)
    """
    # Get the directory where this script is located
    script_dir = Path(__file__).parent
    schema_file = script_dir / schema_path
    seed_file = script_dir / seed_path

    # Resolve database path (can be absolute or relative to project root)
    if not os.path.isabs(db_path):
        # Place database in backend directory if relative path given
        project_root = script_dir.parent
        backend_dir = project_root / "backend"
        db_file = backend_dir / db_path
    else:
        db_file = Path(db_path)

    # Ensure parent directory exists
    db_file.parent.mkdir(parents=True, exist_ok=True)

    print(f"Initializing database at: {db_file}")

    try:
        # Connect to database (creates file if it doesn't exist)
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()

        # Read and execute schema
        print(f"Loading schema from: {schema_file}")
        with open(schema_file, 'r') as f:
            schema_sql = f.read()

        cursor.executescript(schema_sql)
        print("✓ Schema initialized successfully")

        # Load seed data if file exists
        if seed_file.exists():
            print(f"Loading seed data from: {seed_file}")
            with open(seed_file, 'r') as f:
                seed_sql = f.read()
            cursor.executescript(seed_sql)
            print("✓ Seed data loaded successfully")

        # Commit changes
        conn.commit()

        # Verify tables were created
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        print(f"\nCreated tables: {', '.join([t[0] for t in tables])}")

        # Show counts
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM todos")
        todo_count = cursor.fetchone()[0]

        print(f"Users: {user_count}")
        print(f"Todos: {todo_count}")

        print("\n✓ Database initialization completed successfully!")

    except sqlite3.Error as e:
        print(f"✗ Database error: {e}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError as e:
        print(f"✗ File not found: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"✗ Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)
    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    # Parse command line arguments
    import argparse

    parser = argparse.ArgumentParser(description="Initialize the todo app database")
    parser.add_argument(
        "--db",
        default="app.db",
        help="Database file path (default: app.db in backend directory)"
    )
    parser.add_argument(
        "--schema",
        default="schema.sql",
        help="Schema SQL file (default: schema.sql)"
    )
    parser.add_argument(
        "--seed",
        default="seed.sql",
        help="Seed data SQL file (default: seed.sql)"
    )
    parser.add_argument(
        "--no-seed",
        action="store_true",
        help="Skip loading seed data"
    )

    args = parser.parse_args()

    seed_path = None if args.no_seed else args.seed
    init_database(args.db, args.schema, seed_path)
