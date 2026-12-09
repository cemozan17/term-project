# Quality and Traceability

| Coverage | Verification |
| --- | --- |
| FR-01–04 | Integration tests for project lifecycle, archive restrictions, and epic priority |
| FR-05–08 | Integration and browser checks for editing criteria, filtering, and linked-case navigation |
| FR-09–13 | Integration tests for ordered steps, independent copies, and history preservation |
| FR-14–17 | Integration tests for lifecycle, duplicate membership, and cross-project rejection |
| FR-18–21 | Unit tests for status precedence and integration tests for sprint scoping, run revisions, and concurrent writes |
| FR-22–24 | Browser demo test for board updates in a second tab, retest, and run history |

## Minimum automated scenarios

| Scenario | Expected outcome |
| --- | --- |
| One failed step and one unrecorded step | Test Failed |
| All steps passed | Test Passed |
| One passed step and a remaining unrecorded step | Test Waiting |
| Any linked test failed, even with unfinished tests | Requirement Failed |
| All linked tests passed in the selected sprint | Requirement Verified |
| No linked tests, or at least one waiting with no failures | Requirement Waiting for Tests |
| A passing run exists only in another sprint | Current sprint requirement stays Waiting for Tests |
| Test steps change after a completed run | Old run details remain readable and current verification needs a new run |
| Two clients update the same version of a run | One update succeeds and the stale client receives a conflict |
| Restart after saving a result | Persisted run and board state are readable |
| Attempt to complete a run or change membership after closure | Write is rejected and the final board stays readable |

## Release evidence

- Published VibeHub application URL, healthy release and replica state, and reviewer access confirmed.
- Passing pipeline link and security check or scan result for the release.
- README with local prerequisites, env variable names, migration, run, test, and demo steps.
- Traceability matrix reconciled against any detailed rubric. Demo rehearsed and known gaps recorded.
- AI-use log with a dated entry for each meaningful contribution.

## AI-use log template

| Date | Tool | Task | Output used and changes made | Mistake observed and correction | Verification |
| --- | --- | --- | --- | --- | --- |
| YYYY-MM-DD | Tool name | What you asked it to do | What the team reviewed or changed | Record an actual example | Test, review, or link |

Review AI-assisted code against the same pipeline gates as other code. Each contributor should be able to explain their changes during the demo.
