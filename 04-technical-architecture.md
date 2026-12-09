# Technical Architecture

## Proposed stack

Use a single Go web service with server-rendered HTML templates, CSS, and minimal browser JavaScript. Store data in PostgreSQL on VibeHub, subject to database availability in the course tenant. Build one OCI image. Confirm the existing repo before adopting the stack. Preserve a viable existing stack if it already supports the assignment.

| Layer | Responsibility |
| --- | --- |
| HTTP and templates | Routing, validation feedback, pages, and a small JSON board endpoint |
| Application services | Project, sprint, and test-run use cases with transaction boundaries |
| Domain | Sprint transitions and pure test and requirement status rules |
| Persistence | SQL queries, constraints, transactions, and versioned migrations |
| Runtime | Health endpoints, structured logs, graceful shutdown, env-based configuration |

## Data model

| Entity | Key fields and relationships |
| --- | --- |
| Project | ID, title, description, archived timestamp |
| Epic | ID, project ID, title, description, priority |
| Requirement | ID, epic ID, title, description, acceptance criteria |
| Sprint | ID, project ID, name, state, optional dates, closure timestamp |
| Sprint requirement | Unique pair of sprint ID and requirement ID |
| Test case | ID, requirement ID, title, description, definition revision |
| Test step | ID, case ID, position, action, expected result |
| Test run | ID, case ID, sprint ID, definition revision, started/completed timestamps |
| Step result | Run ID, position, action and expected-result snapshot, outcome, recorded timestamp |
| Closed sprint snapshot | Sprint ID and final requirement/status records captured at closure |

Use foreign keys and unique constraints for membership, step positions, and snapshot positions. Check project ownership across epic, requirement, sprint, and case at the service/query boundary. Index parent IDs and latest-run lookup by sprint, case, and start order. Use UTC timestamps in storage.

## Execution and consistency

Start runs in a transaction that copies step definitions into result rows. Permit one unfinished run per case per sprint. A step update locks the run, verifies the sprint and run are editable, saves the outcome, and completes the run once all steps have outcomes. Use a version check to reject stale edits. Repeating a successfully saved outcome must not create another run or another step row. Lock or revalidate sprint state during result updates and closure. Block closure while a run is unfinished.

Derive current statuses from persisted results in one shared domain implementation. The sprint board reads a consistent snapshot of its scoped requirements and latest runs. A case revision change invalidates the prior run for current verification while preserving history. Capture the closed board in the same transaction that closes the sprint.

## Runtime and security

- Read `PORT` and `DATABASE_URL` from the environment. Keep secrets out of code, image layers, logs, and chat.
- Validate all writes server-side, use parameterized SQL and escaped templates, and protect state-changing browser forms against CSRF.
- Use VibeHub access controls for reviewer access in the base release. Confirm accessibility before demo. Per-project application RBAC is an optional extension.
- Add `/healthz` for liveness and `/readyz` for a bounded database check. Keep the app stateless, run as a non-root user, pin base images, configure resource limits, and handle graceful shutdown.
- Run versioned migrations through one release step using a lock if supported. Use backward-compatible schema changes where possible so the previous image remains deployable.
