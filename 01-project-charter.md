# Project Charter

## Objective

Give a software team one place to plan what it will deliver and see which requirements its tests verify. A PM can open a sprint, a business analyst can specify acceptance criteria, and a QA analyst can run linked tests. Each result updates the requirement and sprint board.

## Stakeholders and ownership

| Role | Responsibility |
| --- | --- |
| Course instructor | Assignment scope and demo assessment |
| Team PM | Scope, milestone tracking, decisions, and demo coordination |
| Business analyst | Requirements, acceptance criteria, and traceability review |
| QA owner | Test plan, result rules, regression evidence, and rehearsal |
| Engineering and release owner | Architecture, implementation, CI checks, and VibeHub release |
 
Assign named owners at kickoff. One student can own multiple areas. These are team responsibilities and product personas. Authentication and per-project authorization are optional extensions.

## Release scope

- Project and epic management.
- Functional requirements and acceptance criteria.
- Linked test cases with ordered steps and duplication.
- Sprint planning, lifecycle, execution results, and history.
- Automatic status calculation and a live sprint board.
- VibeHub publication, persistent database, CI security gate, README, and AI-use log.

Optional backlog: per-project RBAC, evidence attachments, and human-reviewed AI suggestions. Sequence these after required work passes acceptance. A team demo account and sanitized example data are sufficient for the core demo, subject to access arrangements.

## Success criteria

1. A reviewer can perform the instructor's demo on the deployed release.
2. The UI exposes the chain from epic through requirement, test case, step, and result.
3. A failed step updates the requirement and sprint board after the saved result.
4. Test results survive a service restart and remain visible in history.
5. The release has a passing pipeline, a healthy service, and reproducible run instructions.

## Kickoff decisions

Confirm the repository and branch, owners, due date and submission format, database option, and reviewer access. Confirm whether an itemized FR rubric exists. Use the relative milestone plan until calendar dates are known.
