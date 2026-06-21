import sqlite3
from datetime import date

DB_FILE = "inventory.db"


def get_connection():
    """Open and return a connection to the SQLite database."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    """Create the assets table if it doesn't already exist."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assets (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            hostname    TEXT NOT NULL,
            ip_address  TEXT NOT NULL UNIQUE,
            asset_type  TEXT NOT NULL,
            status      TEXT NOT NULL DEFAULT 'Active',
            added_date  TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def add_asset(hostname, ip_address, asset_type, status):
    """Insert a new asset into the database."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO assets (hostname, ip_address, asset_type, status, added_date)
            VALUES (?, ?, ?, ?, ?)
        """, (hostname, ip_address, asset_type, status, date.today().isoformat()))
        conn.commit()
        print(f"✓ Asset '{hostname}' added successfully.")
    except sqlite3.IntegrityError:
        print(f"✗ Error: IP address '{ip_address}' already exists in the database.")
    finally:
        conn.close()


def list_assets():
    """Return all assets from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM assets")
    rows = cursor.fetchall()
    conn.close()
    return rows


def search_assets(keyword):
    """Search assets by hostname, IP, type, or status."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM assets
        WHERE hostname   LIKE ?
           OR ip_address LIKE ?
           OR asset_type LIKE ?
           OR status     LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))
    rows = cursor.fetchall()
    conn.close()
    return rows


def delete_asset(asset_id):
    """Delete an asset by its ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT hostname FROM assets WHERE id = ?", (asset_id,))
    row = cursor.fetchone()
    if row is None:
        print(f"✗ Error: No asset found with ID {asset_id}.")
        conn.close()
        return
    cursor.execute("DELETE FROM assets WHERE id = ?", (asset_id,))
    conn.commit()
    print(f"✓ Asset '{row['hostname']}' deleted successfully.")
    conn.close()
