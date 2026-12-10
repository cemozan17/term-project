from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def derive_test_status(statuses):
    if "Failed" in statuses:
        return "Failed"
    if statuses and all(status == "Passed" for status in statuses):
        return "Passed"
    return "Pending"


def derive_requirement_status(statuses):
    if "Failed" in statuses:
        return "Failed"
    if statuses and all(status == "Passed" for status in statuses):
        return "Verified"
    return "Waiting for Tests"


class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(30), default="Active")


class Epic(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(
        db.Integer, db.ForeignKey("project.id"), nullable=False
    )
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    priority = db.Column(db.String(30), nullable=False, server_default="Medium")
    status = db.Column(db.String(30), default="Open")


class Requirement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(
        db.Integer, db.ForeignKey("project.id"), nullable=False
    )
    epic_id = db.Column(db.Integer, db.ForeignKey("epic.id"))
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    acceptance_criteria = db.Column(db.Text)
    priority = db.Column(db.String(30), default="Medium")
    status = db.Column(db.String(30), default="Open")
    test_cases = db.relationship("TestCase")

    @property
    def verification_status(self):
        return derive_requirement_status([case.latest_status for case in self.test_cases])


sprint_requirement = db.Table(
    "sprint_requirement",
    db.Column("sprint_id", db.ForeignKey("sprint.id"), primary_key=True),
    db.Column("requirement_id", db.ForeignKey("requirement.id"), primary_key=True),
)


class Sprint(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(
        db.Integer, db.ForeignKey("project.id"), nullable=False
    )
    name = db.Column(db.String(100), nullable=False)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    status = db.Column(db.String(30), default="Planned")
    requirements = db.relationship(
        "Requirement", secondary=sprint_requirement, order_by="Requirement.id"
    )


class TestCase(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    requirement_id = db.Column(
        db.Integer, db.ForeignKey("requirement.id"), nullable=False
    )
    title = db.Column(db.String(150), nullable=False)
    steps = db.Column(db.Text)
    expected_result = db.Column(db.Text)
    ordered_steps = db.relationship(
        "TestStep", order_by="TestStep.position", cascade="all, delete-orphan"
    )
    executions = db.relationship("TestExecution", order_by="TestExecution.id.desc()")

    @property
    def latest_status(self):
        return self.executions[0].status if self.executions else "Pending"


class TestStep(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    test_case_id = db.Column(
        db.Integer, db.ForeignKey("test_case.id"), nullable=False
    )
    position = db.Column(db.Integer, nullable=False)
    instruction = db.Column(db.Text, nullable=False)

    __table_args__ = (db.UniqueConstraint("test_case_id", "position"),)


class TestExecution(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    test_case_id = db.Column(
        db.Integer, db.ForeignKey("test_case.id"), nullable=False
    )
    actual_result = db.Column(db.Text)
    status = db.Column(db.String(30), default="Pending")
    execution_date = db.Column(db.DateTime)
    notes = db.Column(db.Text)
    step_results = db.relationship(
        "TestStepResult", order_by="TestStepResult.position", cascade="all, delete-orphan"
    )


class TestStepResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    execution_id = db.Column(db.Integer, db.ForeignKey("test_execution.id"), nullable=False)
    test_step_id = db.Column(db.Integer, db.ForeignKey("test_step.id"), nullable=False)
    position = db.Column(db.Integer, nullable=False)
    instruction = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(30), nullable=False)

    __table_args__ = (db.UniqueConstraint("execution_id", "test_step_id"),)
