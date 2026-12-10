"""Settings of the ledger, read from environment variables."""

import os

# Where the data lives. By default, a SQLite file next to where the API runs.
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///ledger.db")

# The origins the browser may call the API from, separated by commas.
CORS_ORIGINS = os.environ.get(
    "CORS_ORIGINS", "http://localhost:5500,http://127.0.0.1:5500"
).split(",")
