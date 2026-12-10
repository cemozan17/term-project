import os
from datetime import date, datetime
from flask import Flask, jsonify, render_template, request, redirect, url_for, abort
from sqlalchemy import inspect, text
from sqlalchemy.orm import selectinload
from models import (
    db, Project, Epic, Requirement, Sprint, TestCase, TestExecution, TestStep, TestStepResult,
    derive_test_status,
)
app = Flask(__name__)


def split_test_steps(value):
    return [line.strip() for line in (value or "").splitlines() if line.strip()]

database_url = os.environ.get(
    "DATABASE_URL", "sqlite:///projecttrack.db"
)

if database_url.startswith("postgres://"):
    database_url = database_url.replace(
        "postgres://", "postgresql+psycopg://", 1
    )
elif database_url.startswith("postgresql://"):
    database_url = database_url.replace(
        "postgresql://", "postgresql+psycopg://", 1
    )

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()
    with db.engine.begin() as connection:
        schema = inspect(connection)
        columns = {column["name"] for column in schema.get_columns("epic")}
        if "priority" not in columns:
            connection.execute(text(
                "ALTER TABLE epic ADD COLUMN priority VARCHAR(30) DEFAULT 'Medium' NOT NULL"
            ))
        if "acceptance_criteria" not in {column["name"] for column in schema.get_columns("requirement")}:
            connection.execute(text("ALTER TABLE requirement ADD COLUMN acceptance_criteria TEXT"))
        stored_steps = db.select(TestStep.id).where(TestStep.test_case_id == TestCase.id)
        legacy_cases = connection.execute(
            db.select(TestCase.id, TestCase.steps).where(
                TestCase.steps.is_not(None), ~stored_steps.exists()
            )
        ).all()
        for case_id, steps in legacy_cases:
            records = [
                {"test_case_id": case_id, "position": position, "instruction": step}
                for position, step in enumerate(split_test_steps(steps), 1)
            ]
            if records:
                connection.execute(TestStep.__table__.insert(), records)


@app.route("/")
def home():
    project_count = Project.query.count()
    execution_counts = dict(db.session.query(
        TestExecution.status, db.func.count(TestExecution.id)
    ).group_by(TestExecution.status).all())
    recent_projects = Project.query.order_by(
        Project.id.desc()
    ).limit(5).all()

    return render_template(
        "index.html",
        project_count=project_count,
        requirement_count=Requirement.query.count(),
        active_sprint_count=Sprint.query.filter_by(status="Active").count(),
        test_case_count=TestCase.query.count(),
        execution_counts=execution_counts,
        recent_projects=recent_projects
    )

PROJECT_STATUSES = ("Active", "Planned", "Completed", "Archived")
EPIC_STATUSES = ("Open", "In Progress", "Completed", "Archived")
PRIORITIES = ("Low", "Medium", "High")


@app.route("/projects", methods=["GET", "POST"])
@app.route("/projects/<int:project_id>/edit", methods=["GET", "POST"])
def projects(project_id=None):
    project = db.get_or_404(Project, project_id) if project_id is not None else None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()
        status = request.form.get("status", "Active")

        if not name or len(name) > 150:
            abort(400, "Invalid project name")

        if status not in PROJECT_STATUSES:
            abort(400, "Invalid project status")

        if project is None:
            project = Project()
            db.session.add(project)
        project.name = name
        project.description = description
        project.status = status
        db.session.commit()

        return redirect(url_for("projects"))

    project_list = Project.query.order_by(Project.id.desc()).all()

    return render_template(
        "projects.html", projects=project_list, editing=project, statuses=PROJECT_STATUSES
    )

@app.route("/epics", methods=["GET", "POST"])
@app.route("/epics/<int:epic_id>/edit", methods=["GET", "POST"])
def epics(epic_id=None):
    epic = db.get_or_404(Epic, epic_id) if epic_id is not None else None
    if request.method == "POST":
        project_id = epic.project_id if epic else request.form.get("project_id", type=int)
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        status = request.form.get("status", "Open")

        if not title or len(title) > 150:
            abort(400)

        if not project_id or not db.session.get(Project, project_id):
            abort(400)

        priority = request.form.get("priority", "Medium")
        if status not in EPIC_STATUSES or priority not in PRIORITIES:
            abort(400, "Invalid epic status or priority")

        if epic is None:
            epic = Epic(project_id=project_id)
            db.session.add(epic)
        epic.title = title
        epic.description = description
        epic.status = status
        epic.priority = priority
        db.session.commit()

        return redirect(url_for("epics"))

    project_list = Project.query.all()
    epic_list = db.session.query(Epic, Project.name).join(
        Project, Epic.project_id == Project.id
    ).order_by(Epic.id.desc()).all()

    return render_template(
        "epics.html",
        projects=project_list,
        epics=epic_list, editing=epic, statuses=EPIC_STATUSES, priorities=PRIORITIES
    )
@app.route("/requirements", methods=["GET", "POST"])
@app.route("/requirements/<int:requirement_id>/edit", methods=["GET", "POST"])
def requirements(requirement_id=None):
    requirement = db.get_or_404(Requirement, requirement_id) if requirement_id is not None else None
    if request.method == "POST":
        project_id = requirement.project_id if requirement else request.form.get("project_id", type=int)
        epic_value = request.form.get("epic_id", "")
        epic_id = request.form.get("epic_id", type=int)
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        acceptance_criteria = request.form.get("acceptance_criteria", "").strip()
        priority = request.form.get("priority", "Medium")
        status = request.form.get("status", "Open")

        if not project_id or not title or len(title) > 150:
            abort(400)

        if not db.session.get(Project, project_id):
            abort(400)

        if priority not in PRIORITIES:
            abort(400, "Invalid requirement priority")
        if status not in ("Open", "In Progress", "Completed"):
            abort(400, "Invalid requirement status")

        if epic_value:
            if not epic_id:
                abort(400, "Select a valid epic")
            epic = db.session.get(Epic, epic_id)
            if not epic or epic.project_id != project_id:
                abort(400)

        if requirement is None:
            requirement = Requirement(project_id=project_id)
            db.session.add(requirement)
        requirement.epic_id = epic_id
        requirement.title = title
        requirement.description = description
        requirement.acceptance_criteria = acceptance_criteria
        requirement.priority = priority
        requirement.status = status
        db.session.commit()

        return redirect(url_for("requirements"))

    project_list = Project.query.all()
    epic_list = Epic.query.all()

    project_filter = request.args.get("project_id", type=int)
    priority_filter = request.args.get("priority", "")
    status_filter = request.args.get("status", "")
    query = db.session.query(
        Requirement, Project.name, Epic.title
    ).options(
        selectinload(Requirement.test_cases).selectinload(TestCase.executions)
    ).join(
        Project, Requirement.project_id == Project.id
    ).outerjoin(
        Epic, Requirement.epic_id == Epic.id
    )
    if project_filter is not None:
        query = query.filter(Requirement.project_id == project_filter)
    if priority_filter:
        query = query.filter(Requirement.priority == priority_filter)
    if status_filter:
        query = query.filter(Requirement.status == status_filter)
    requirement_list = query.order_by(Requirement.id.desc()).all()

    return render_template(
        "requirements.html",
        projects=project_list,
        epics=epic_list,
        requirements=requirement_list, editing=requirement,
        project_filter=project_filter, priority_filter=priority_filter,
        status_filter=status_filter, priorities=PRIORITIES,
        statuses=("Open", "In Progress", "Completed")
    )
SPRINT_STATUSES = ("Planned", "Active", "Completed")


@app.route("/sprints", methods=["GET", "POST"])
def sprints():
    if request.method == "POST":
        project_id = request.form.get("project_id", type=int)
        name = request.form.get("name", "").strip()
        status = request.form.get("status", "Planned")

        if not project_id or not db.session.get(Project, project_id):
            abort(400, "Select a valid project")
        if not name or len(name) > 100:
            abort(400, "Invalid sprint name")
        if status not in SPRINT_STATUSES:
            abort(400, "Invalid sprint status")

        try:
            start_date = date.fromisoformat(request.form.get("start_date", ""))
            end_date = date.fromisoformat(request.form.get("end_date", ""))
        except ValueError:
            abort(400, "Enter valid start and end dates")
        if end_date < start_date:
            abort(400, "End date must be on or after the start date")

        db.session.add(Sprint(
            project_id=project_id, name=name, start_date=start_date,
            end_date=end_date, status=status
        ))
        db.session.commit()
        return redirect(url_for("sprints"))

    sprint_list = db.session.query(Sprint, Project.name).join(
        Project, Sprint.project_id == Project.id
    ).order_by(Sprint.id.desc()).all()
    return render_template(
        "sprints.html", projects=Project.query.order_by(Project.name).all(),
        sprints=sprint_list, statuses=SPRINT_STATUSES
    )


@app.route("/sprints/<int:sprint_id>", methods=["GET", "POST"])
def manage_sprint(sprint_id):
    sprint = db.get_or_404(
        Sprint, sprint_id,
        options=[selectinload(Sprint.requirements).selectinload(
            Requirement.test_cases
        ).selectinload(TestCase.executions)]
    )
    if request.method == "POST":
        status = request.form.get("status")
        if status not in SPRINT_STATUSES:
            abort(400, "Invalid sprint status")
        sprint.status = status
        db.session.commit()
        return redirect(url_for("manage_sprint", sprint_id=sprint.id))

    assigned_ids = {requirement.id for requirement in sprint.requirements}
    available = Requirement.query.filter_by(project_id=sprint.project_id).order_by(
        Requirement.title, Requirement.id
    ).all()
    return render_template(
        "sprint_detail.html", sprint=sprint, statuses=SPRINT_STATUSES,
        available=[requirement for requirement in available if requirement.id not in assigned_ids]
    )


@app.get("/sprints/<int:sprint_id>/verification")
def sprint_verification(sprint_id):
    sprint = db.get_or_404(
        Sprint, sprint_id,
        options=[selectinload(Sprint.requirements).selectinload(
            Requirement.test_cases
        ).selectinload(TestCase.executions)]
    )
    return jsonify({requirement.id: requirement.verification_status for requirement in sprint.requirements})


@app.get("/requirements/verification")
def requirements_verification():
    requirements = db.session.scalars(
        db.select(Requirement).options(
            selectinload(Requirement.test_cases).selectinload(TestCase.executions)
        )
    )
    return jsonify({requirement.id: requirement.verification_status for requirement in requirements})


@app.post("/sprints/<int:sprint_id>/requirements")
def change_sprint_requirements(sprint_id):
    with db.session.begin():
        sprint = db.session.execute(
            db.select(Sprint).where(Sprint.id == sprint_id).with_for_update()
        ).scalar_one_or_none()
        if sprint is None:
            abort(404)
        requirement_id = request.form.get("requirement_id", type=int)
        requirement = db.session.get(Requirement, requirement_id) if requirement_id else None
        action = request.form.get("action")
        if requirement is None or requirement.project_id != sprint.project_id:
            abort(400, "Select a requirement from the sprint project")
        if action == "add":
            if requirement not in sprint.requirements:
                sprint.requirements.append(requirement)
        elif action == "remove":
            if requirement in sprint.requirements:
                sprint.requirements.remove(requirement)
        else:
            abort(400, "Invalid membership action")
    return redirect(url_for("manage_sprint", sprint_id=sprint_id))


@app.route("/test-cases", methods=["GET", "POST"])
def test_cases():
    if request.method == "POST":
        requirement_id = request.form.get("requirement_id", type=int)
        title = request.form.get("title", "").strip()
        steps = split_test_steps(request.form.get("steps", ""))
        expected_result = request.form.get("expected_result", "").strip()

        if not requirement_id or not db.session.get(Requirement, requirement_id):
            abort(400, "Select a valid requirement")
        if not title or len(title) > 150 or not steps or not expected_result:
            abort(400, "Enter a title, steps and expected result")

        db.session.add(TestCase(
            requirement_id=requirement_id, title=title,
            expected_result=expected_result,
            ordered_steps=[
                TestStep(position=position, instruction=step)
                for position, step in enumerate(steps, 1)
            ]
        ))
        db.session.commit()
        return redirect(url_for(
            "test_cases", requirement_id=request.args.get("requirement_id", type=int)
        ))

    parents = db.session.query(Requirement.id, Requirement.title, Project.name).join(
        Project, Requirement.project_id == Project.id
    ).order_by(Project.name, Requirement.title, Requirement.id).all()
    requirement_filter = request.args.get("requirement_id", type=int)
    requirement = db.get_or_404(Requirement, requirement_filter) if requirement_filter is not None else None
    query = db.session.query(TestCase, Requirement.title, Project.name).join(
        Requirement, TestCase.requirement_id == Requirement.id
    ).join(Project, Requirement.project_id == Project.id)
    if requirement is not None:
        query = query.filter(TestCase.requirement_id == requirement.id)
    records = query.order_by(TestCase.id.desc()).all()
    return render_template("test_cases.html", parents=parents, records=records, requirement=requirement)


STEP_STATUSES = ("Pending", "Passed", "Failed")


@app.post("/test-cases/<int:case_id>/copy")
def copy_test_case(case_id):
    source = db.get_or_404(TestCase, case_id)
    suffix = " (copy)"
    copy = TestCase(
        requirement_id=source.requirement_id,
        title=source.title[:150 - len(suffix)] + suffix,
        expected_result=source.expected_result,
        ordered_steps=[
            TestStep(position=step.position, instruction=step.instruction)
            for step in source.ordered_steps
        ]
    )
    db.session.add(copy)
    db.session.commit()
    return redirect(url_for("test_cases", requirement_id=source.requirement_id))


@app.route("/test-executions", methods=["GET", "POST"])
def test_executions():
    if request.method == "POST":
        test_case_id = request.form.get("test_case_id", type=int)
        actual_result = request.form.get("actual_result", "").strip()
        notes = request.form.get("notes", "").strip()

        test_case = db.session.get(TestCase, test_case_id) if test_case_id else None
        if test_case is None or not test_case.ordered_steps:
            abort(400, "Select a valid test case with steps")
        results = []
        for step in test_case.ordered_steps:
            status = request.form.get(f"step_{step.id}")
            if status not in STEP_STATUSES:
                abort(400, "Select a valid result for each step")
            results.append(TestStepResult(
                test_step_id=step.id, position=step.position,
                instruction=step.instruction, status=status
            ))
        try:
            execution_date = datetime.strptime(
                request.form.get("execution_date", ""), "%Y-%m-%dT%H:%M"
            )
        except ValueError:
            abort(400, "Enter a valid execution date and time")

        db.session.add(TestExecution(
            test_case_id=test_case_id, status=derive_test_status([row.status for row in results]),
            actual_result=actual_result, execution_date=execution_date, notes=notes,
            step_results=results
        ))
        db.session.commit()
        return redirect(url_for("test_executions"))

    parents = db.session.query(TestCase.id, TestCase.title, Requirement.title).join(
        Requirement, TestCase.requirement_id == Requirement.id
    ).order_by(Requirement.title, TestCase.title, TestCase.id).all()
    selected_id = request.args.get("test_case_id", type=int)
    selected = db.get_or_404(TestCase, selected_id) if selected_id is not None else None
    records = db.session.query(TestExecution, TestCase.title, Requirement.title).options(
        selectinload(TestExecution.step_results)
    ).join(
        TestCase, TestExecution.test_case_id == TestCase.id
    ).join(Requirement, TestCase.requirement_id == Requirement.id).order_by(
        TestExecution.id.desc()
    ).all()
    return render_template(
        "test_executions.html", parents=parents, records=records,
        statuses=STEP_STATUSES, selected=selected
    )


@app.route("/healthz")
def health():
    return jsonify(status="healthy"), 200


@app.route("/readyz")
def readiness():
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify(status="ready"), 200
    except Exception:
        db.session.rollback()
        return jsonify(status="not ready"), 503


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
