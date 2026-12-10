import pytest

from models import derive_requirement_status, derive_test_status


@pytest.mark.parametrize(("results", "test_status", "requirement_status"), [
    ([], "Pending", "Waiting for Tests"),
    (["Pending"], "Pending", "Waiting for Tests"),
    (["Passed", "Pending"], "Pending", "Waiting for Tests"),
    (["Passed", "Passed"], "Passed", "Verified"),
    (["Failed", "Pending"], "Failed", "Failed"),
    (["Passed", "Failed"], "Failed", "Failed"),
])
def test_status_rules(results, test_status, requirement_status):
    assert derive_test_status(results) == test_status
    assert derive_requirement_status(results) == requirement_status
