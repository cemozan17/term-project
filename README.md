# ProjectTrack

ProjectTrack is a CENG413 term project for tracking projects, epics, requirements,
sprints, test cases and test results. The dashboard summarizes the records stored
in the database.

## Local setup

Use Python 3.12. From the repository root, run:

```sh
python -m venv .venv
```

Activate with `source .venv/bin/activate` on macOS/Linux or
`.\.venv\Scripts\Activate.ps1` in PowerShell.
Then run:

```sh
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:8080. Flask creates the SQLite tables in
`instance/projecttrack.db` on first run. Run the integration test with
`python -m pytest -q`.

## Container configuration

| Environment variable | Purpose |
| --- | --- |
| `DATABASE_URL` | PostgreSQL connection URL. Required by the container. Both `postgres://` and `postgresql://` are accepted. |
| `PORT` | HTTP port. Defaults to `8080`. |

The PostgreSQL server must be reachable when the Gunicorn worker starts. The
application creates missing tables at startup, so the configured database user
needs permission to create them. Provide the connection URL through the
deployment platform's secret configuration.

```sh
docker build -t projecttrack .
docker run --rm -p 8080:8080 -e DATABASE_URL projecttrack
```

Export `DATABASE_URL` in the shell before running the container. Use
`GET /healthz` for process liveness and `GET /readyz` for database readiness.
Readiness returns HTTP 503 when the running application cannot query the database.

## Demo walkthrough

1. Create a project and an epic.
2. Add a requirement to that project and select its epic. Show how selecting a
   different project filters the epic list.
3. Create an active sprint using a valid date range.
4. Create a test case for the requirement, then record a Passed result and a
   Failed result from separate runs.
5. Return to the dashboard and match its counts to the records just created.
6. Explain how Flask validates submitted values, how the SQLAlchemy foreign
   keys connect the records, and how the two health endpoints differ.

See [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) for verification results and
remaining delivery steps.
