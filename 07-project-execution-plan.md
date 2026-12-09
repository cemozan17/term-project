# Traceboard Project Execution Plan

**Project** — CENG413 - 20262027  
**Planning baseline** — Three relative weeks, to be dated once the submission deadline and team availability are confirmed.  
**Starting point** — VibeHub and Codex were connected and a project read succeeded. A previous read showed no running release. Confirm the current state at kickoff.

Complete each level's exit condition before counting it as done. Independent work within a level can proceed in parallel. Assign a named owner for each role at kickoff. PM coordinates delivery, Engineering implements, QA verifies, and Release manages CI and VibeHub.

| Level | Target | Owner | Evidence |
| --- | --- | --- | --- |
| 0. Kickoff | Week 1 start | PM | Owners, scope, and deadline status recorded |
| 1. Design and foundation | Week 1 | Engineering | Reviewed workflow, healthy app skeleton, passing CI |
| 2. First working release | Week 1 end | Engineering and Release | Published authoring flow with persistent data |
| 3. Planning and execution | Week 2 | Engineering | Sprint and test execution with verified status rules |
| 4. Live board and acceptance | Week 2 end | QA and Engineering | Complete demo works across two browser tabs |
| 5. Release candidate | Week 3 | Release and QA | Deployed candidate and release evidence |
| 6. Demo and submission | Week 3 end or confirmed due date | PM | Rehearsal passed and submission receipt recorded |
| 7. Closeout | After submission | PM | Evidence archived and remaining issues handed over |

## Level 0 — Kickoff and scope

- [ ] **0.1** Read the assignment slides and confirm the deadline, submission format, and any detailed FR rubric through course materials. Record pending answers with an owner.
- [ ] **0.2** Assign owners and agree on review, testing, and deployment responsibilities. Confirm which team members can access GitHub and VibeHub.
- [ ] **0.3** Inspect the repository and the live VibeHub project. Record the source branch, existing code, current release state, and database provisioning options.
- [ ] **0.4** Open team issues for FR-01 through FR-24 and the engineering deliverables. Give each issue acceptance criteria, a dependency where applicable, and a target level.
- [ ] **0.5** Agree on an English-first UI and documentation. Review the demo flow with the team and keep bonus features in a later backlog.

**Exit condition:** Required scope, owners, initial repo state, delivery risks, and the deadline or its confirmation owner are recorded.

## Level 1 — Design and foundation

- [ ] **1.1** Review the core screens, data model, status rules, and sprint transitions. Agree on how reruns, unfinished steps, and closed sprints behave.
- [ ] **1.2** Confirm the stack against the existing repository. Set up local development with PostgreSQL and versioned migrations.
- [ ] **1.3** Build the application shell, navigation, env-based configuration, and health/readiness endpoints.
- [ ] **1.4** Add a pinned, non-root container build and a CI baseline for formatting, static analysis, and tests.
- [ ] **1.5** Verify that a teammate can start the app from the README and that the app can connect to a test database.

**Exit condition:** The skeleton runs locally and in a container, migrations apply, probes behave correctly, and CI passes.

## Level 2 — Authoring and first VibeHub release

- [ ] **2.1** Implement project creation, editing and archiving, then epic management and priority (FR-01–04).
- [ ] **2.2** Implement requirements, acceptance criteria, filters, and linked-test navigation (FR-05–08).
- [ ] **2.3** Implement test-case authoring, ordered steps, edits, and copying (FR-09–13).
- [ ] **2.4** Configure the VibeHub database, resource limits, environment variables, and probes. Build and deploy the first authoring slice.
- [ ] **2.5** Create a sample record in the deployed app and verify that it survives a service restart. Record the URL, commit, and image.

**Exit condition:** The team can create a project, epic, requirement, and linked test case in a healthy VibeHub release with persistent storage.

## Level 3 — Sprint planning and test execution

- [ ] **3.1** Implement sprint creation, requirement membership, and Planned → Active → Closed transitions (FR-14–17).
- [ ] **3.2** Start a test run from an active sprint. Capture the test step definitions and save step-level outcomes (FR-18–19).
- [ ] **3.3** Implement and unit-test shared rules for Passed, Failed, Waiting for Tests, and Verified (FR-20–21).
- [ ] **3.4** Add chronological run history and verify that a retest preserves the previous results (FR-24).
- [ ] **3.5** Add integration checks for duplicate membership, invalid transitions, changed test definitions, and stale writes.

**Exit condition:** A requirement can be assigned, tested, and retested, and the correct result and history can be retrieved consistently.

## Level 4 — Live board and acceptance

- [ ] **4.1** Build the sprint board with status columns, counts, and links to the relevant requirements and tests (FR-22).
- [ ] **4.2** Update the current view after saving a step and refresh another open board without a manual reload (FR-23).
- [ ] **4.3** Walk through every FR acceptance outcome. Log defects against their FR IDs and fix issues that block the required flow.
- [ ] **4.4** Rehearse the demo with two tabs. Fail one step, show the board update, rerun successfully, and show both runs in history.
- [ ] **4.5** Review keyboard access, English copy, empty states, and validation feedback.

**Exit condition:** The demo works from a clean project and all 24 planned FR outcomes have recorded acceptance evidence.

## Level 5 — Release candidate

- [ ] **5.1** Finish the CI security checks and run unit, integration, and container checks on the release commit.
- [ ] **5.2** Deploy the candidate to VibeHub. Verify probes, replicas, migrations, persistence, and instructor access.
- [ ] **5.3** Review the published release's package findings and assessment. Triage findings, prioritize Critical and High issues, and rebuild and rescan after fixes.
- [ ] **5.4** Finish the run instructions and AI-use log. Capture the application URL, commit, image, pipeline result, and scan status.
- [ ] **5.5** If delivery capacity remains and the required scope has passed, review bonus work separately before including it in the candidate.

**Exit condition:** A reachable release passes the smoke test, CI is green, and security findings have a recorded disposition.

## Level 6 — Demo and submission

- [ ] **6.1** Rehearse against the deployed release using the reviewer access path. Prepare example data and assign a presenter for each segment.
- [ ] **6.2** Rehearse explaining the status logic, schema, and CI checks. Each contributor should be ready to explain a file they worked on.
- [ ] **6.3** Verify the final URL, required links, and attachments against the instructor's submission instructions.
- [ ] **6.4** Submit through the confirmed course channel and record the receipt or other submission evidence.

**Exit condition:** The demonstrated release is accessible and submission is confirmed.

## Level 7 — Closeout

- [ ] **7.1** Record the submitted release, pipeline evidence, and any feedback in the team workspace.
- [ ] **7.2** Document deferred features, known issues, and any follow-up owner.
- [ ] **7.3** Verify the review environment remains available for the required grading period.

**Exit condition:** The team can identify the exact submitted version and any outstanding responsibilities.

## PM cadence and scope decisions

- At each team check-in, update completed tasks, next tasks, blockers, and owners. Escalate access or deadline blockers as soon as they affect a milestone.
- Review the exit condition at each level. Record evidence in the issue tracker before marking the level done.
- If the schedule slips, defer bonus work first, then review remaining work against the instructor's required outcomes.
- Use the [planning index](PLANNING-README.md) for detailed requirements, architecture, operational checks, and test coverage.
