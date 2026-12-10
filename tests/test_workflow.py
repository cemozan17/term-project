import importlib
import re

import pytest


@pytest.fixture
def application(monkeypatch, tmp_path):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'projecttrack.db'}")
    module = importlib.import_module("app")
    with module.app.app_context():
        yield module.app, module.db
        module.db.session.remove()
        module.db.engine.dispose()


def test_project_workflow(application):
    app, db = application
    client = app.test_client()

    routes = ("/", "/projects", "/epics", "/requirements", "/sprints",
              "/test-cases", "/test-executions")
    for route in routes:
        page = client.get(route)
        assert page.status_code == 200
        assert all(f'href="{link}"'.encode() in page.data for link in routes)
        assert f'href="{route}" class="active" aria-current="page"'.encode() in page.data

    for name in ("Portal", "Other Project"):
        assert client.post("/projects", data={"name": name}).status_code == 302
    for project_id, title in ((1, "Accounts"), (2, "Other Epic")):
        assert client.post("/epics", data={
            "project_id": project_id, "title": title,
        }).status_code == 302

    requirement = {"project_id": 1, "epic_id": 1, "title": "Sign in"}
    for change in ({"epic_id": 2}, {"epic_id": 0}, {"epic_id": "bad"},
                   {"priority": "bad"}, {"status": "bad"}, {"project_id": 99}):
        assert client.post("/requirements", data=requirement | change).status_code == 400

    workflow = (
        ("/requirements", requirement, b"Accounts"),
        ("/requirements", requirement | {"epic_id": "", "title": "Sign out"}, b"Sign out"),
        ("/sprints", {"project_id": 1, "name": "Sprint One", "status": "Active",
                      "start_date": "2026-12-10", "end_date": "2026-12-12"}, b"Sprint One"),
        ("/test-cases", {"requirement_id": 1, "title": "Valid login",
                         "steps": "Open sign-in page\n\nSubmit credentials",
                         "expected_result": "Dashboard opens"}, b"Portal / Sign in"),
        ("/test-executions", {"test_case_id": 1, "status": "Passed",
                              "actual_result": "Dashboard opened",
                              "execution_date": "2026-12-10T10:30"}, b"Sign in / Valid login"),
    )

    for route, data, _ in workflow:
        response = client.post(route, data=data)
        assert response.status_code == 302
        assert response.location == route

    db.session.remove()
    db.engine.dispose()
    for route, _, label in workflow:
        assert label in app.test_client().get(route).data
    assert re.findall(rb"<strong>(\d+)</strong>", client.get("/").data) == [
        b"2", b"2", b"1", b"1", b"1", b"0", b"0",
    ]

    assert client.get("/projects/1/edit").status_code == 200
    assert client.post("/projects/1/edit", data={
        "name": "Renamed Portal", "status": "Archived",
    }).status_code == 302
    assert client.post("/epics/1/edit", data={
        "title": "Archived Accounts", "priority": "Invalid", "status": "Archived",
    }).status_code == 400
    assert client.post("/epics/1/edit", data={
        "title": "Archived Accounts", "priority": "High", "status": "Archived",
        "project_id": 2,
    }).status_code == 302
    epics = client.get("/epics").data
    assert b"Archived Accounts" in epics and b"High" in epics
    requirements = client.get("/requirements").data
    assert b"Renamed Portal" in requirements and b"Archived Accounts" in requirements
    assert client.post("/requirements/1/edit", data=requirement | {
        "title": "Sign in updated", "acceptance_criteria": "Reject invalid credentials",
        "priority": "High", "status": "In Progress",
    }).status_code == 302
    filtered = client.get("/requirements?project_id=1&priority=High&status=In+Progress").data
    assert b"Reject invalid credentials" in filtered and b"Sign out" not in filtered
    assert b"Valid login" in client.get("/test-cases?requirement_id=1").data
    assert b"Valid login" not in client.get("/test-cases?requirement_id=2").data
    copy = client.post("/test-cases/1/copy", follow_redirects=True)
    assert b"Valid login (copy)" in copy.data
    from models import TestCase

    original, duplicate = TestCase.query.order_by(TestCase.id).all()
    assert [step.instruction for step in duplicate.ordered_steps] == [
        "Open sign-in page", "Submit credentials",
    ]
    assert duplicate.ordered_steps[0].id != original.ordered_steps[0].id
