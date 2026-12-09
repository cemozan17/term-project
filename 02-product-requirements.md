# Product Requirements

The following identifiers form a proposed backlog within the instructor's published ranges. Each row describes an observable outcome.

| ID | Requirement and acceptance outcome |
| --- | --- |
| FR-01 | Create a project with a title and optional description. It appears in the project list. |
| FR-02 | Edit project details. Reopening the project shows saved values. |
| FR-03 | Archive a project. It leaves the default active list and remains accessible in the archived view with history. |
| FR-04 | Create and edit epics in a project. Each epic displays a priority and its linked requirements. |
| FR-05 | Create a functional requirement under an epic with a title, description, and acceptance criteria. |
| FR-06 | Update a requirement and its acceptance criteria. Existing test and sprint links remain intact. |
| FR-07 | Filter requirements by epic and verification status. Results match the selected filters. |
| FR-08 | Open a requirement and see its linked tests and their current outcomes. |
| FR-09 | Create a test case from a requirement. The case appears in that requirement's test list. |
| FR-10 | Edit a test case's title and description. Completed runs keep their recorded snapshots. |
| FR-11 | Add and edit ordered steps, each with an action and expected result. |
| FR-12 | Reorder or remove steps in the current definition. The next run uses the new definition. |
| FR-13 | Copy a test case with its steps into the same requirement. The copy has its own ID and empty run history. |
| FR-14 | Create a named sprint under a project, initially Planned. |
| FR-15 | Add requirements from the sprint's project. Duplicate assignments are prevented. |
| FR-16 | Remove a requirement from a Planned or Active sprint. Its tests and run history remain available. |
| FR-17 | Move a sprint from Planned to Active to Closed. Closed sprint membership is frozen. |
| FR-18 | Start a test run from an Active sprint for a case linked to one of its requirements. |
| FR-19 | Save Pass or Fail for each step in the run. A new step result starts as Not Run. |
| FR-20 | Calculate the case outcome from its step outcomes using the status rules below. |
| FR-21 | Calculate requirement status from all of its current test cases in the selected sprint. |
| FR-22 | Show each sprint requirement and its status on the sprint board. |
| FR-23 | Refresh the affected test, requirement, and board after a result saves, without manual page reload. |
| FR-24 | Show chronological test-run history with sprint, timestamps, and recorded step results. |

## Status and lifecycle rules

- **Test case:** Any failed step gives Failed. All steps must pass to give Passed. Otherwise the case is Waiting. A zero-step case cannot start a run.
- **Requirement:** Any failed case gives Failed. At least one linked case and all cases passed gives Verified. An empty case list or any unfinished case gives Waiting for Tests.
- **Current result:** Use the most recently started run for the case in the selected sprint, including a run in progress. A test with a changed step definition needs a fresh run. A run in another sprint does not verify this sprint's requirement.
- **History:** A completed run is immutable. Record a correction in a new run. On sprint closure store the final board and retain run history.
- **Project archive:** Archived projects are read-only and keep their historical views.

Sprint-scoped verification, treatment of missing tests, retest behavior, and frozen closed boards are proposed product decisions where the briefing leaves details open.
