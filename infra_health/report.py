from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from infra_health.models import CheckResult, Status, overall_status


@dataclass(frozen=True)
class HealthReport:
    generated_at: str
    status: Status
    results: list[CheckResult]

    def to_dict(self) -> dict[str, object]:
        return {
            "generated_at": self.generated_at,
            "status": self.status.value,
            "results": [result.to_dict() for result in self.results],
        }


def build_report(results: list[CheckResult]) -> HealthReport:
    return HealthReport(
        generated_at=datetime.now(UTC).isoformat(),
        status=overall_status(results),
        results=results,
    )


def render_report(report: HealthReport, output_format: str) -> str:
    if output_format == "json":
        return json.dumps(report.to_dict(), indent=2)

    if output_format == "markdown":
        lines = [
            "# Infrastructure Health Report",
            "",
            f"- Generated: {report.generated_at}",
            f"- Overall status: {report.status.value}",
            "",
            "| Check | Status | Message |",
            "| --- | --- | --- |",
        ]
        lines.extend(
            f"| {result.name} | {result.status.value} | {result.message} |"
            for result in report.results
        )
        lines.append("")
        return "\n".join(lines)

    raise ValueError(f"Unsupported output format: {output_format}")


def write_report(report: HealthReport, output: Path, output_format: str) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_report(report, output_format), encoding="utf-8")
    return output

