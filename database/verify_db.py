#!/usr/bin/env python3
"""
Database Verification Script
Verifies the database schema and displays statistics
"""

import sqlite3
import sys
from pathlib import Path


def verify_database(db_path="app.db"):
    """
    Verify database schema and show statistics.

    Args:
        db_path: Path to the SQLite database file
    """
    # Get the directory where this script is located
    script_dir = Path(__file__).parent

    # Resolve database path
    if not Path(db_path).is_absolute():
        project_root = script_dir.parent
        backend_dir = project_root / "backend"
        db_file = backend_dir / db_path
    else:
        db_file = Path(db_path)

    if not db_file.exists():
        print(f"✗ Database file not found: {db_file}")
        print(f"Run 'python init_db.py' to initialize the database")
        sys.exit(1)

    print(f"Verifying database at: {db_file}")
    print("=" * 60)

    try:
        conn = sqlite3.connect(db_file)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # Check tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
        tables = [row[0] for row in cursor.fetchall()]

        print(f"\n📊 Tables ({len(tables)}):")
        for table in tables:
            print(f"  - {table}")

        # Check indexes
        cursor.execute("SELECT name FROM sqlite_master WHERE type='index' ORDER BY name;")
        indexes = [row[0] for row in cursor.fetchall()]

        print(f"\n🔍 Indexes ({len(indexes)}):")
        for index in indexes:
            print(f"  - {index}")

        # Check triggers
        cursor.execute("SELECT name FROM sqlite_master WHERE type='trigger' ORDER BY name;")
        triggers = [row[0] for row in cursor.fetchall()]

        print(f"\n⚡ Triggers ({len(triggers)}):")
        for trigger in triggers:
            print(f"  - {trigger}")

        # Users table statistics
        print(f"\n👥 Users:")
        cursor.execute("SELECT COUNT(*) as count FROM users")
        user_count = cursor.fetchone()[0]
        print(f"  Total: {user_count}")

        if user_count > 0:
            cursor.execute("SELECT email, created_at FROM users ORDER BY created_at LIMIT 5")
            print("  Sample users:")
            for row in cursor.fetchall():
                print(f"    - {row['email']} (created: {row['created_at']})")

        # Todos table statistics
        print(f"\n✓ Todos:")
        cursor.execute("SELECT COUNT(*) as count FROM todos")
        todo_count = cursor.fetchone()[0]
        print(f"  Total: {todo_count}")

        cursor.execute("SELECT COUNT(*) as count FROM todos WHERE completed = 1")
        completed_count = cursor.fetchone()[0]
        print(f"  Completed: {completed_count}")
        print(f"  Active: {todo_count - completed_count}")

        # Priority breakdown
        cursor.execute("""
            SELECT priority, COUNT(*) as count
            FROM todos
            GROUP BY priority
            ORDER BY priority
        """)
        print("  By priority:")
        priority_names = {0: "Low", 1: "Normal", 2: "High", 3: "Urgent"}
        for row in cursor.fetchall():
            priority = row['priority']
            count = row['count']
            name = priority_names.get(priority, "Unknown")
            print(f"    - {name} ({priority}): {count}")

        # Sample todos
        if todo_count > 0:
            cursor.execute("""
                SELECT title, completed, priority, due_date
                FROM todos
                ORDER BY priority DESC, due_date ASC
                LIMIT 5
            """)
            print("  Sample todos:")
            for row in cursor.fetchall():
                status = "✓" if row['completed'] else "○"
                priority = row['priority']
                due = row['due_date'] or "no due date"
                print(f"    {status} [{priority}] {row['title']} ({due})")

        # Database size
        db_size = db_file.stat().st_size
        db_size_kb = db_size / 1024
        print(f"\n💾 Database size: {db_size_kb:.2f} KB")

        print("\n" + "=" * 60)
        print("✓ Database verification completed successfully!")

    except sqlite3.Error as e:
        print(f"✗ Database error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"✗ Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)
    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Verify the todo app database")
    parser.add_argument(
        "--db",
        default="app.db",
        help="Database file path (default: app.db in backend directory)"
    )

    args = parser.parse_args()
    verify_database(args.db)
