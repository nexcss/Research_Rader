# storage/migrations/003_backfill_created_at.py
"""
Migration to backfill created_at where NULL in papers table.
"""

import sqlite3
import os
from datetime import datetime, timezone

def migrate(db_path: str = 'storage/radar.db'):
    """Apply backfill migration for created_at."""
    db_dir = os.path.dirname(db_path)
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir, exist_ok=True)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    print("[Migration 003] Backfilling created_at where NULL...")
    
    # Check if created_at column exists first
    cursor.execute("PRAGMA table_info(papers)")
    columns = [row[1] for row in cursor.fetchall()]
    if "created_at" not in columns:
        print("  - created_at column does not exist yet. Skipping backfill.")
        conn.close()
        return

    # Fetch rows where created_at is null
    cursor.execute("SELECT id, published_date, ingested_at FROM papers WHERE created_at IS NULL")
    rows = cursor.fetchall()
    
    now_str = datetime.now(timezone.utc).isoformat()
    for row in rows:
        paper_id, pub_date, ingested_at = row
        val = pub_date or ingested_at or now_str
        cursor.execute("UPDATE papers SET created_at = ? WHERE id = ?", (val, paper_id))
    
    conn.commit()
    conn.close()
    print(f"✓ Backfilled created_at for {len(rows)} papers.")

if __name__ == '__main__':
    migrate()
