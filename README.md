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
docker run --rm --cpus 1 --memory 512m -p 8080:8080 -e DATABASE_URL projecttrack
```

Export `DATABASE_URL` in the shell before running the container. Use
`GET /healthz` for process liveness and `GET /readyz` for database readiness.
Readiness returns HTTP 503 when the running application cannot query the database.
The example limits are for a local smoke test. Set CPU and memory limits for the
service in VibeHub as part of deployment.

## CI checks

GitHub Actions runs `python -m pytest -q` and audits the pinned Python
dependencies with `pip-audit` on pushes and pull requests. The VibeHub image
scan and live endpoint checks are part of deployment.

## Demo walkthrough

1. As PM, create a project, give its epic a priority, and open an active sprint.
2. As business analyst, add a functional requirement under the epic and enter
   its acceptance criteria. Add the requirement to the sprint.
3. As QA, create a test case with at least two ordered steps under the
   requirement. Open the sprint board in a second tab.
4. Run the test and mark one step Failed. The sprint board and requirement
   show Failed after the next refresh. Open Execution History to show the
   individual step results.
5. Run the same test again with every step Passed. The requirement becomes
   Verified once all its linked tests have passed. Show both runs in history.
6. Explain which foreign keys carry traceability, where the status rules are
   tested, and how the two health endpoints differ.

## VibeHub Deployment

ProjectTrack is deployed on the VibeHub platform using a Docker-based container configuration.

The deployment process includes:
- Building the application Docker image.
- Configuring the PostgreSQL database connection.
- Setting the required environment variables.
- Deploying the application as a VibeHub service.
- Performing security scanning and build verification.
- Checking application health and database readiness endpoints.

### Deployment Verification

| Check | Purpose |
|---|---|
| Docker Build | Verify that the application image builds successfully. |
| Security Scan | Identify potential security vulnerabilities. |
| Health Check | Verify that the application process is running. |
| Readiness Check | Verify database connectivity. |
| Live Functional Tests | Verify that the deployed application works correctly. |

### Application Health Endpoints

- `/healthz` – Checks whether the application process is alive.
- `/readyz` – Checks whether the application can communicate with its database.

## Implemented Modules

ProjectTrack includes the following modules:

- Projects Management
- Epics Management
- Requirements Management
- Sprint Management
- Test Cases Management
- Test Executions and Execution History
- Dashboard and Project Statistics

## Testing and Quality Assurance

- Integration tests are executed using pytest.
- GitHub Actions runs automated tests and dependency security audits.
- Live functional tests verify application behavior after deployment.
- Test execution history stores individual test step results.
- Requirement statuses are updated according to linked test results.

## Project Documentation

For detailed development progress, completed verification activities and remaining delivery steps, see [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md).
## AI use log

| Tool | Task | Changes made during review | Mistake corrected |
| --- | --- | --- | --- |
| ChatGPT Codex | Read the course brief and extend the Flask app across FR-01–24. | Preserved existing records, added ordered steps and run history, and verified the status rules on SQLite and PostgreSQL. | The sprint membership test initially reused a Flask application context across requests, which left a transaction open. The fixture now uses normal request lifetimes. |


