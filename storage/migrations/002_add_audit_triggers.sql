-- storage/migrations/002_add_audit_triggers.sql
-- Run with: sqlite3 storage/radar.db < storage/migrations/002_add_audit_triggers.sql

-- Trigger to log INSERT into papers
CREATE TRIGGER IF NOT EXISTS papers_after_insert
AFTER INSERT ON papers
FOR EACH ROW
BEGIN
    INSERT INTO audit_log (entity_type, entity_id, change_type, changed_fields, changed_by, changed_at, run_id)
    VALUES (
        'paper',
        NEW.id,
        'INSERT',
        json_object(
            'title', NEW.title,
            'arxiv_id', NEW.arxiv_id,
            'authors', NEW.authors
        ),
        'ingestion_pipeline',
        CURRENT_TIMESTAMP,
        NEW.created_run_id
    );
END;

-- Trigger to log UPDATE to papers (status changes, dedup marking, etc.)
CREATE TRIGGER IF NOT EXISTS papers_after_update
AFTER UPDATE ON papers
FOR EACH ROW
BEGIN
    INSERT INTO audit_log (entity_type, entity_id, change_type, changed_fields, changed_by, changed_at, run_id)
    VALUES (
        'paper',
        NEW.id,
        'UPDATE',
        json_object(
            'dedup_status', json_object('old', OLD.dedup_status, 'new', NEW.dedup_status),
            'duplicate_of_id', json_object('old', OLD.duplicate_of_id, 'new', NEW.duplicate_of_id),
            'version_count', json_object('old', OLD.version_count, 'new', NEW.version_count)
        ),
        'ingestion_pipeline',
        CURRENT_TIMESTAMP,
        COALESCE(NEW.created_run_id, OLD.created_run_id)
    );
END;
