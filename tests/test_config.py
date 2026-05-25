from __future__ import annotations

from infra_health.config import load_config


def test_load_config_reads_thresholds_and_checks(tmp_path):
    config_path = tmp_path / "health.yml"
    config_path.write_text(
        """
thresholds:
  cpu_percent_warn: 70
http_checks:
  - name: App
    url: https://example.com
tcp_checks:
  - name: SSH
    host: example.com
    port: 22
ssl_checks:
  - name: TLS
    host: example.com
""",
        encoding="utf-8",
    )

    config = load_config(config_path)

    assert config.thresholds.cpu_percent_warn == 70
    assert config.http_checks[0].name == "App"
    assert config.tcp_checks[0].port == 22
    assert config.ssl_checks[0].port == 443

