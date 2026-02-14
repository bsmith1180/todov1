# Database Schema

This directory contains the database schema and initialization scripts for the Todo application.

## Files

- **schema.sql** - Complete database schema with tables, indexes, and triggers
- **seed.sql** - Sample data for development and testing
- **init_db.py** - Python script to initialize the database
- **verify_db.py** - Python script to verify database schema and show statistics

## Database Schema

### Tables

#### users
Stores user authentication and profile information.

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key (autoincrement) |
| email | TEXT | User email (unique, not null) |
| password_hash | TEXT | Hashed password (not null) |
| created_at | DATETIME | Account creation timestamp |
| updated_at | DATETIME | Last update timestamp |

#### todos
Stores todo items associated with users.

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key (autoincrement) |
| user_id | INTEGER | Foreign key to users table |
| title | TEXT | Todo title (not null) |
| description | TEXT | Detailed description (optional) |
| completed | BOOLEAN | Completion status (default: false) |
| priority | INTEGER | Priority level 0-3 (default: 0) |
| due_date | DATETIME | Due date (optional) |
| created_at | DATETIME | Creation timestamp |
| updated_at | DATETIME | Last update timestamp |

### Priority Levels

- **0** - Low
- **1** - Normal
- **2** - High
- **3** - Urgent

### Indexes

- `idx_todos_user_id` - Optimize queries by user
- `idx_todos_completed` - Optimize filtering by completion status
- `idx_todos_due_date` - Optimize queries by due date
- `idx_users_email` - Optimize user lookups by email

### Triggers

- `update_users_timestamp` - Automatically updates `updated_at` when user record changes
- `update_todos_timestamp` - Automatically updates `updated_at` when todo record changes

## Initialization

### Option 1: Using Python Script (Recommended)

Initialize the database with schema and seed data:

```bash
cd database
python init_db.py
```

Initialize without seed data:

```bash
python init_db.py --no-seed
```

Specify custom database location:

```bash
python init_db.py --db /path/to/custom.db
```

### Option 2: Using SQLite CLI

Initialize schema only:

```bash
sqlite3 ../backend/app.db < schema.sql
```

Initialize with seed data:

```bash
sqlite3 ../backend/app.db < schema.sql
sqlite3 ../backend/app.db < seed.sql
```

### Option 3: Verify Database

Check database schema and statistics:

```bash
python verify_db.py
```

This will display:
- All tables, indexes, and triggers
- User and todo counts
- Sample data
- Database file size

### Option 3: Verify Database

Check database schema and statistics:

```bash
python verify_db.py
```

This will display:
- All tables, indexes, and triggers
- User and todo counts
- Sample data
- Database file size


## Seed Data

The seed data includes:

- **2 test users** (alice@example.com, bob@example.com)
  - Password for both: `password123`
- **9 sample todos** with various priorities and due dates

## Reset Database

To completely reset the database:

```bash
# Remove existing database
rm ../backend/app.db

# Reinitialize
python init_db.py
```

## Schema Changes

When making schema changes:

1. Update `schema.sql` with your changes
2. If using SQLAlchemy models in the backend, ensure they match
3. Test with a fresh initialization: `python init_db.py`
4. Consider creating a migration script for production deployments

## Notes

- The database uses SQLite with foreign key constraints enabled
- All timestamps use UTC
- Cascade delete: When a user is deleted, all their todos are automatically deleted
- The schema includes automatic timestamp updates via triggers
