# storage/migrations/001_add_event_logging.py
"""
Migration to add structured event logging tables.
Run this ONCE to set up the schema.
"""

import os
import sqlite3

def migrate(db_path: str = 'storage/radar.db'):
    """Apply migration to existing database."""
    
    # Ensure relative or absolute directory exists
    db_dir = os.path.dirname(db_path)
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir, exist_ok=True)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("[1/4] Creating events table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id TEXT NOT NULL,
            correlation_id TEXT NOT NULL,
            event_type TEXT NOT NULL,
            timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
            source TEXT,
            paper_id INTEGER,
            metadata JSON,
            severity TEXT DEFAULT 'INFO',
            FOREIGN KEY (paper_id) REFERENCES papers(id)
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_event_run_id ON events(run_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_event_correlation ON events(correlation_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_event_type ON events(event_type)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_event_timestamp ON events(timestamp)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_event_paper_id ON events(paper_id)")
    
    print("[2/4] Creating audit_log table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entity_type TEXT NOT NULL,
            entity_id INTEGER NOT NULL,
            change_type TEXT NOT NULL,
            changed_fields JSON,
            changed_by TEXT DEFAULT 'system',
            changed_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
            run_id TEXT
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_audit_entity ON audit_log(entity_type, entity_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_audit_changed_at ON audit_log(changed_at)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_audit_run_id ON audit_log(run_id)")
    
    print("[3/4] Creating metrics_daily table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS metrics_daily (
            date DATE PRIMARY KEY,
            papers_discovered INTEGER DEFAULT 0,
            papers_deduplicated INTEGER DEFAULT 0,
            papers_summarized INTEGER DEFAULT 0,
            papers_updated INTEGER DEFAULT 0,
            errors_count INTEGER DEFAULT 0,
            warnings_count INTEGER DEFAULT 0,
            run_success BOOLEAN,
            avg_processing_time_seconds REAL,
            sources_queried JSON
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_metrics_date ON metrics_daily(date)")
    
    print("[4/4] Adding audit columns to papers table...")
    try:
        cursor.execute("ALTER TABLE papers ADD COLUMN created_at DATETIME")
    except sqlite3.OperationalError:
        print("  - created_at column already exists")
    
    try:
        cursor.execute("ALTER TABLE papers ADD COLUMN updated_at DATETIME")
    except sqlite3.OperationalError:
        print("  - updated_at column already exists")
    
    try:
        cursor.execute("ALTER TABLE papers ADD COLUMN created_run_id TEXT")
    except sqlite3.OperationalError:
        print("  - created_run_id column already exists")
    
    try:
        cursor.execute("ALTER TABLE papers ADD COLUMN dedup_status TEXT DEFAULT 'new'")
    except sqlite3.OperationalError:
        print("  - dedup_status column already exists")
    
    try:
        cursor.execute("ALTER TABLE papers ADD COLUMN duplicate_of_id INTEGER")
    except sqlite3.OperationalError:
        print("  - duplicate_of_id column already exists")
    
    try:
        cursor.execute("ALTER TABLE papers ADD COLUMN version_count INTEGER DEFAULT 1")
    except sqlite3.OperationalError:
        print("  - version_count column already exists")
    
    try:
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_paper_dedup_status ON papers(dedup_status)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_paper_created_run ON papers(created_run_id)")
    except sqlite3.OperationalError:
        pass
    
    conn.commit()
    conn.close()
    print("✓ Migration complete!")

if __name__ == '__main__':
    migrate()
