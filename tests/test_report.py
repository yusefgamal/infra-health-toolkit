from __future__ import annotations

from infra_health.models import CheckResult, Status
from infra_health.report import build_report, render_report


def test_build_report_sets_overall_status():
    report = build_report([CheckResult("Disk", Status.WARN, "high", {})])

    assert report.status == Status.WARN


def test_render_report_markdown_contains_table():
    report = build_report([CheckResult("Disk", Status.PASS, "ok", {})])

    output = render_report(report, "markdown")

    assert output.startswith("# Infrastructure Health Report")
    assert "| Disk | PASS | ok |" in output


def test_render_report_json_contains_status():
    report = build_report([CheckResult("Disk", Status.PASS, "ok", {})])

    output = render_report(report, "json")

    assert '"status": "PASS"' in output

