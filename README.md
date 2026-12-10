# smd-app
Personal finance ledger for the command line: balances, spending and monthly reports from a CSV file.
## Run it

    uv run ledger balance
    uv run ledger spending

## Run it with Docker

The API, the database (PostgreSQL) and the web page run together with Docker Compose.

1. Copy `.env.example` to `.env` and choose a password in `POSTGRES_PASSWORD`:

        cp .env.example .env

2. Start everything:

        docker compose up --build

3. Open the page at <http://localhost:8080>. The API is at <http://localhost:8000>.

4. Load the CSV file into the database (run this on your laptop, not in a container; replace `<password>` with the value in `.env`):

        DATABASE_URL=postgresql+psycopg://ledger:<password>@localhost:5432/ledger uv run ledger import

The data is kept in PostgreSQL, in the named volume `pgdata`, so it survives a restart. Stop the application with `docker compose down`. Do not use `-v`: it deletes the data.

The API reads two settings from the environment: `DATABASE_URL` (default: a SQLite file) and `CORS_ORIGINS` (default: `http://localhost:5500,http://127.0.0.1:5500`).

## Roadmap

- Monthly report of income and spending
- A database instead of a CSV file
- A web API and a dashboard

## Author

alifahasnanda
