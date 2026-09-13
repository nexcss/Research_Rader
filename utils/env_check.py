"""Startup environment validation.

Call ``validate_env()`` early — before any module touches ``os.getenv`` — to
fail fast with a clear message instead of silently using empty strings or
crashing deep in a call stack.
"""

import os
import sys

from dotenv import load_dotenv

load_dotenv()

# Vars that MUST be set and non-empty for the app to function.
REQUIRED_ENV_VARS: list[str] = [
    "LLM_API_KEY",
    "LLM_BASE_URL",
    "LLM_MODEL",
]

# Vars that SHOULD be set but are non-fatal if missing.
OPTIONAL_ENV_VARS: list[str] = [
    "SEMANTIC_SCHOLAR_API_KEY",
    "CHROMA_HOST",
    "CHROMA_PORT",
]


def validate_env() -> list[str]:
    """Check required env vars exist and are non-empty.

    Returns a list of warning messages for optional vars that are unset.
    Raises ``SystemExit`` if any required var is missing.
    """
    missing = [v for v in REQUIRED_ENV_VARS if not os.getenv(v)]
    if missing:
        print(
            f"\n❌ Missing required environment variables: {', '.join(missing)}\n"
            f"   Copy .env.example → .env and fill in the values.\n",
            file=sys.stderr,
        )
        sys.exit(1)

    warnings: list[str] = []
    for var in OPTIONAL_ENV_VARS:
        if not os.getenv(var):
            warnings.append(f"⚠️  Optional env var {var} is not set.")
    return warnings
