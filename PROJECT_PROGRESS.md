# ProjectTrack — CENG413 Term Project

## 1. Purpose and scope
ProjectTrack is a team project management web application for tracking projects, epics, requirements, sprints, test cases and test execution results.
The instructor's [term project briefing](https://github.com/mehmet-kahraman/okan-uni-ceng413/blob/main/Term%20Project/TermProject.pptx) defines the required workflow. The Go showcase prompt in the same folder is an example for a different application.

## 2. Technology and repository
- Python, Flask, Flask-SQLAlchemy, Jinja2, HTML and CSS.
- SQLite for local development; PostgreSQL 17 verified in a local integration run through DATABASE_URL. Live deployment uses managed PostgreSQL 16.6 connected through VibeHub. Database connectivity and application readiness were successfully verified in the deployed environment.
- Repository: https://github.com/cemozan17/term-project
- Shared branch: main.
- Local development: activate the virtual environment, install dependencies with `pip install -r requirements.txt`, then run `python app.py`. Open http://127.0.0.1:8080.

## 3. Existing structure
- app.py: Flask routes, database configuration, dashboard, projects, epics, requirements, sprints, test cases, test executions, and health/readiness endpoints.
- models.py: Project, Epic, Requirement, Sprint, TestCase, TestExecution models.
- templates/index.html: dashboard.
- templates/projects.html: project creation and listing.
- templates/epics.html: epic creation and listing.
- templates/requirements.html: requirement creation, listing, project and epic association, priority and status selection.

- static/style.css: shared styling.
- requirements.txt, .gitignore, README.md.

## 4. Existing data model (verify against current code)
- Project: id, name, description, status.
- Epic: id, project_id, title, description, status.
- Requirement: id, project_id, epic_id (optional), title, description, priority, status.
- Sprint: id, project_id, name, start_date, end_date, status.
- TestCase: id, requirement_id, title, steps, expected_result.
- TestExecution: id, test_case_id, actual_result, status, execution_date, notes.
- Relationships: Project → Epic/Requirement/Sprint; Epic → Requirement; Requirement → TestCase; TestCase → TestExecution.

## 5. Progress checklist
- [x] Initial Flask application and database models created.
- [x] Dashboard displays actual project count and recent projects.
- [x] Projects creation/listing implemented and manually tested.
- [x] Epics creation/listing implemented and manually tested.
- [x] Navigation between Dashboard, Projects, Epics and Requirements implemented.
- [x] Initial code and Epics changes pushed to GitHub main.
- [x] Requirements creation/listing implemented and manually tested.
- [x] Requirement association with Project and Epic tested.
- [x] Requirement priority and status selection tested.
- [x] Sprints module.
- [x] Test Cases module.
- [x] Test Executions module.
- [x] Connect remaining dashboard counters to database queries.
- [x] Verify full navigation, input validation, persistence and module relationships.
- [x] Improve table readability on narrow screens.
- [x] Confirm any additional required CRUD, roles or workflow features against assignment.
- [x] Dockerfile, .dockerignore and production server configuration.
- [x] Verify /healthz and /readyz, environment configuration and PostgreSQL integration.
- [x] VibeHub build, security scan, deployment and live smoke tests.
- [x] Complete README and presentation preparation.

## 6. Implementation summary

All required modules were implemented and verified according to the instructor's term project briefing.

The application includes project, epic, requirement, sprint, test case and test execution management. Database relationships, input validation, status transitions and execution history were tested.

Integration testing, PostgreSQL compatibility, Docker configuration, VibeHub deployment and live functional verification were also completed.

Detailed implementation progress and verification results are provided in the following sections.

##7. Manual test evidence

- Project creation, listing and dashboard statistics were tested successfully.
- Epic creation and project association were tested successfully.
- Requirement creation, editing, filtering and project/epic associations were verified.
- Sprint creation, requirement assignment and sprint status updates were tested.
- Test case creation, editing, copying and requirement associations were verified.
- Test executions with Passed, Failed and Pending step results were tested.
- Automatic test status calculation, requirement verification updates and execution history were verified.
- The complete functional workflow was manually tested on the live VibeHub deployment on 12 December 2026. All listed scenarios passed.
- PostgreSQL connectivity, application health checks and deployment readiness were also verified.


## 8. Team and Git workflow
- Çağla has implemented the initial application, dashboard project data, Projects and Epics. Remaining task ownership should be agreed by the team; do not assume assignments are final.
- Before starting: `git status`, `git fetch origin`, then `git pull --ff-only origin main` if the working tree is clean and main is the intended branch.
- If there are local changes, divergence or conflicts, stop and coordinate; do not overwrite another teammate's work or force push.
- Coordinate changes to shared files (app.py, models.py, templates, CSS). Prefer separate branches and pull requests if working concurrently.
- Review `git diff` and stage only intended files. Review `git diff --cached` and `git diff --cached --check` before committing.
- Never commit tokens, passwords, .env files, virtual environments or local database files. Review .gitignore and staged content.
- Commit with a descriptive message; push only after testing and team/user approval. Update this progress file in the same commit where practical.

## 9. VibeHub and delivery
- VibeHub MCP access was approved. The web service is linked to the GitHub main branch.
- Use environment variables for configuration, no secrets in GitHub, non-root Docker container, port 8080 (respect PORT), health/readiness endpoints, production WSGI server and graceful shutdown.
- Keep runtime stateless; use external database for persistent production data.
- Build, review security findings, resolve blockers, then deploy with approval. Verify live application and endpoints.
- Submit GitHub link and prepare to demonstrate the project in VibeHub and explain the code. Confirm exact submission requirements with instructor.
- VibeHub release 20261210.3 is deployed and publicly reachable at https://ceng413-20262027.okan-uni.atptech.services.

## 10. Instructions for AI assistants and teammates
Read this file and the latest repository code before making changes. Treat the checklist as a handover record, not proof of current code. Do not rebuild the project from scratch or change the technology/design without agreement. Continue from the first relevant incomplete task, one step at a time. Explain exactly which file and code section to edit. Preserve existing working features. Wait for test results before marking tasks complete. Do not invent test results or claim deployment success without evidence. Ask before commit, push, build or deploy. Keep this file updated with changed files, test outcomes, commit IDs, blockers and the next action. Never request or expose credentials in chat.

## 11. Handover log
| Milestone | Result | Next action |
|---|---|---|
| Initial setup and Projects | Implemented, manually tested, pushed (cf65df7) | Epics |
| Epics | Implemented, manually tested, pushed (d3b0986) | Requirements, after team coordination |

| Sprints module | Verified creation, project association, validation and navigation with Flask test client | Test Cases |

| Test Cases module | Verified creation, requirement association, required fields and list rendering | Test Executions |

| Test Executions module | Verified test case association, execution date and status validation, and pending and completed results | Dashboard counters |

| Connect remaining dashboard counters to database queries | Verified empty categories, active sprint filtering and grouped execution counts | Integration verification |

| Verify full navigation, input validation, persistence and module relationships | Added a passing pytest workflow covering navigation, validation, relationships and file-backed SQLite persistence | Narrow-screen tables |

| Improve table readability on narrow screens | Verified focusable scroll regions across all pages and passing workflow test; visual viewport verification remains open | Assignment review and container setup |

| Dockerfile, .dockerignore and production server configuration | Verified non-root Gunicorn startup and PORT binding with the configured command; image build awaits approval | PostgreSQL and probe verification |

| Verify /healthz and /readyz, environment configuration and PostgreSQL integration | Gunicorn with PORT override and PostgreSQL 17 persisted a project. Healthy probes returned 200; PostgreSQL outage returned readiness 503 and liveness 200. SIGTERM shut down Gunicorn cleanly | README and demo preparation; coordinate VibeHub approval |

| Complete README and presentation preparation | Documented local and container setup, tests, health probes and a six-step demo walkthrough | Confirm the instructor brief and obtain approval for build, push and VibeHub deployment |

## 12. Course Briefing Compliance and Verification

| Briefing block | Implementation and verification |
|---|---|
| FR-01–04 | Implemented editing, archival and epic priority. Verified existing SQLite epic records receive Medium priority and preserve their links. |
| FR-05–08 | Implemented acceptance criteria, editing, project/priority/status filters and a linked test view. Verified with the workflow test. |
| FR-09–13 | Implemented ordered test steps, startup backfill for legacy step text, and independent test case copying. Verified step order and copied step identity. |
| FR-14–17 | Implemented sprint membership and state changes. Tested cross-project rejection, duplicate submissions, removal and state persistence. |
| FR-18–24 | Implemented step results, run history, derived verification and automatic updates on the sprint board and requirement list. Six status rule cases and the workflow test passed. |
| Engineering | Added status unit tests, GitHub Actions with pip-audit, and a digest-pinned base image. GitHub Actions passed. VibeHub security scanning, image build and deployment succeeded. Managed PostgreSQL 16.6 connectivity and hosted health/readiness checks were verified. |
| Documentation and demo | Completed README documentation, AI use log and failed-step/retest demonstration walkthrough. Live VibeHub functional testing was completed successfully on 12 December 2026. Final presentation preparation remains. |

Status rules from slide 6: A failed step makes the test fail. All steps must pass for a test to pass. A failed test makes its requirement fail. All linked tests must pass for the requirement to be verified. Requirements with tests still to run wait for tests.

Login and role permissions, evidence uploads, and AI-assisted product features are optional. Manager, Business Analyst and QA are workflow participants in the required scenarios.

### Release Verification

- GitHub Actions verification succeeded for commit 70df8d6.
- A locally built image ran as non-root against PostgreSQL and returned HTTP 200 for the dashboard and both health probes.
- VibeHub build 20261210.1 stopped at the image security gate. Updated the Debian glibc, OpenSSL and zstd packages and pip targeted by the scan.
- VibeHub build 20261210.2 cleared the original findings but found an older setuptools copy vendored by pip. The runtime image now removes pip and the bundled installer after dependency installation.
- VibeHub build 20261210.3 (b665d98) succeeded. The security gate passed, the SBOM was stored, and no findings with a published fix were reported. The scanner recorded 102 non-gating entries without a published fix. GitHub Actions also passed for b665d98.
- Managed PostgreSQL 16.6 is running and linked to the web service through DATABASE_URL. Release 20261210.3 was running with 1/1 ready replicas and zero restarts at verification time. Pod logs confirmed HTTP 200 for both /healthz and /readyz. The running pod had CPU and memory limits of 300m and 350 MiB.

Public HTTP smoke checks passed for the dashboard, all six module pages, /healthz and /readyz.

### Live Functional Testing — 12 December 2026

**Tested by:** Çağla Eren  
**Environment:** Live VibeHub deployment  
**Status:** Completed

| Test Scenario | Result |
|---|---|
| Project creation and listing | PASS |
| Epic creation and project association | PASS |
| Requirement creation and epic association | PASS |
| Test case creation and requirement association | PASS |
| Test execution with a failed step | PASS |
| Test execution with all steps passed | PASS |
| Test execution with pending steps | PASS |
| Automatic test execution status calculation | PASS |
| Requirement verification status updates | PASS |
| Test execution history | PASS |
| Sprint creation | PASS |
| Requirement assignment to sprint | PASS |
| Requirement removal from sprint | PASS |
| Sprint status update to Completed | PASS |
| Test case copying | PASS |
| Dashboard statistics updates | PASS |

The functional workflow was manually tested on the live VibeHub application using sample project data and simulated test execution results.

Passed, Failed and Pending execution statuses were correctly displayed. Requirement verification and dashboard statistics were updated according to the recorded test results.

All functional scenarios listed above were completed successfully.

Team members do not need to repeat these scenarios unless the relevant application functionality changes.

**Next action:** Final submission checks and presentation preparation.

## VibeHub Market Publication - 12 December 2026

- [x] ProjectTrack successfully published on VibeHub Market.
- [x] Turkish and English descriptions added.
- [x] Seven relevant application tags added.
- [x] Tenant-only visibility configured.
- [x] Application running status verified.
- [x] Application access through Market verified.
- [x] Existing project and test execution records confirmed.

**Status:** Market publication and access verification completed.

**Next action:** Final submission and presentation.
