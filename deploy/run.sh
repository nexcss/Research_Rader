#!/bin/bash
set -e
cd "$(dirname "$0")/.."
echo "Starting ChromaDB..."
mkdir -p chroma_data
chroma run --path ./chroma_data --host localhost --port 8001 > /dev/null 2>&1 &
echo "Waiting for ChromaDB to boot..."
sleep 5
echo "Running schema migrations..."
python3 -c "from storage.models import Base; from storage.manager import StorageManager; Base.metadata.create_all(StorageManager().engine)"
echo "Starting daemon..."
python3 main.py --daemon &
echo "Starting FastAPI backend..."
python3 -m uvicorn api.server:app --host 0.0.0.0 --port 8000 &
wait
