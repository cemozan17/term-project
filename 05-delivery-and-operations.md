# Delivery and Operations

## Milestones

| Milestone | Work in order | Exit condition |
| --- | --- | --- |
| Week 1 — Foundation | Inspect repo and VibeHub settings → record stack decision → create schema, app shell, and pipeline → implement project, epic, requirement, and test authoring → deploy first slice | VibeHub health and readiness pass and an authored record survives restart |
| Week 2 — Core workflow | Implement sprint membership and lifecycle → run snapshots and step results → derived statuses → sprint board and history | Instructor's demonstration flow works locally with automated tests |
| Week 3 — Release | Add board refresh and accessibility polish → verify release security checks → finish README and AI log → release and rehearse | Deployed demo passes the release checklist and evidence is ready |

These are relative milestones based on the instructor's proposal. Make the calendar after the deadline and team capacity are confirmed.

## Implementation order and dependencies

1. **Foundation:** Confirm GitHub source, existing conventions, database provisioning permissions, and available build method. Add container build, health endpoints, CI, and migrations.
2. **Authoring:** Implement FR-01–13 on the persisted schema. Seed demonstration records through a deliberate demo setup command or through the UI.
3. **Planning:** Implement FR-14–17 once requirements exist. Test duplicate and cross-project membership.
4. **Execution:** Implement FR-18–21 and FR-24 over the run schema. Test status and concurrency behavior before adding the board.
5. **Board:** Implement FR-22–23. Connect the refresh behavior and verify it with two browser tabs.
6. **Acceptance:** Rehearse, collect pipeline and deploy evidence, and record the released commit and image.

## CI and deployment

- On pull requests, run formatting checks, `go vet`, unit tests, PostgreSQL integration tests, secret scanning, dependency checks, and container scanning. Archive check results in the pipeline.
- On the release commit, build the pinned non-root image, apply migrations, and publish the image through the project’s configured VibeHub flow.
- Provision the VibeHub database, inject credentials through platform configuration, configure probes and resource limits, and deploy the selected image. Verify the release, replicas, probes, and smoke flow.
- Open the VibeHub assessment and package findings for the deployed release. Investigate findings and apply patched versions as needed, then build and deploy again. The instructor recommends closing Critical and High findings before submission.
- On a failed release, inspect build logs and runtime events, restore the last healthy compatible image where available, and re-run probes and smoke tests. Record the deployed image and migration version.

## Risks

| Risk | Response |
| --- | --- |
| VibeHub access or database provisioning is delayed | Confirm permissions first and test against local PostgreSQL in parallel |
| Detailed rubric or due date arrives later | Reconcile IDs and adjust milestones before committing to optional work |
| Test results or status diverge between screens | Use shared rules and validate cross-screen updates end to end |
| Secrets enter a commit or AI prompt | Scan early and use platform-managed configuration. Rotate any exposed credentials. |
| Demo environment has no healthy release | Deploy an early slice and rehearse using the same access path as reviewers |
