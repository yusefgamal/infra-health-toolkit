from __future__ import annotations

from unittest.mock import patch

from infra_health.cli import main
from infra_health.models import CheckResult, Status


@patch("infra_health.cli.run_checks")
def test_cli_returns_zero_when_checks_pass(mock_run_checks, tmp_path, capsys):
    config_path = tmp_path / "health.yml"
    config_path.write_text("{}", encoding="utf-8")
    mock_run_checks.return_value = [CheckResult("Disk", Status.PASS, "ok", {})]

    exit_code = main(["check", "--config", str(config_path), "--format", "markdown"])

    assert exit_code == 0
    assert "# Infrastructure Health Report" in capsys.readouterr().out


@patch("infra_health.cli.run_checks")
def test_cli_returns_one_when_checks_fail(mock_run_checks, tmp_path):
    config_path = tmp_path / "health.yml"
    config_path.write_text("{}", encoding="utf-8")
    mock_run_checks.return_value = [CheckResult("API", Status.FAIL, "down", {})]

    exit_code = main(["check", "--config", str(config_path)])

    assert exit_code == 1

