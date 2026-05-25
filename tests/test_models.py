from __future__ import annotations

from infra_health.models import CheckResult, Status, overall_status


def test_overall_status_returns_highest_severity():
    results = [
        CheckResult("one", Status.PASS, "ok", {}),
        CheckResult("two", Status.WARN, "warning", {}),
        CheckResult("three", Status.FAIL, "failed", {}),
    ]

    assert overall_status(results) == Status.FAIL


def test_check_result_serializes_status_value():
    result = CheckResult("CPU", Status.PASS, "ok", {"percent": 10})

    assert result.to_dict()["status"] == "PASS"

