# UX and Demo

## Navigation and screens

| Screen | Primary action | What users need to see |
| --- | --- | --- |
| Projects | Create project | Active and archived projects, title, and lifecycle |
| Project overview | Add epic | Epics, priority, and links to requirements and sprints |
| Requirements | Create or filter requirements | Epic, acceptance criteria, linked tests, and sprint context |
| Test case | Edit steps or copy case | Ordered actions, expected outcomes, and previous runs |
| Sprint plan | Add requirements and start sprint | Lifecycle, selected items, and membership editing |
| Sprint board | Open a requirement or run a test | Waiting for Tests, Failed, and Verified columns with counts |
| Test runner | Record Pass or Fail | Expected result, save feedback, and current outcome |
| Run history | Inspect a previous run | Timestamp, sprint, and recorded step outcomes |

Use English labels throughout. Pair colors with visible status text. Forms need associated labels, keyboard access, and field-level errors. Keep user input when validation fails. Boards need a useful empty state and should remain readable as a stacked list on small screens.

After saving a result, render the response immediately on the current screen. Refresh other open sprint boards through polling. Aim for an update within five seconds under normal demo conditions. Pause background refresh when the board is hidden and preserve the last rendered state during a temporary connection error.

## Demo script

1. Create **Campus Portal** and its **Account Access** epic.
2. Add **Reset a forgotten password** with acceptance criteria for sending a reset link and choosing a new password.
3. Create **Sprint 1**, add the requirement, and activate it.
4. Create a linked test with two ordered steps, **Request a reset link** and **Set a new password**.
5. Open the board in a second tab. The requirement should start in **Waiting for Tests**.
6. Run the case. Pass the first step and fail the second. Show the test and requirement as **Failed** and the board card moving without a manual reload.
7. Start another run, pass both steps, and show **Verified**. Open run history to show the failed run alongside the retest.
