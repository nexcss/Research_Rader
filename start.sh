#!/bin/bash
# ResearchRadar Launcher Wrapper
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
chmod +x "$SCRIPT_DIR/start.py"
exec "$SCRIPT_DIR/start.py" "$@"
