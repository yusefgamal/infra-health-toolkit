from __future__ import annotations

from infra_health.config import HealthConfig
from infra_health.models import CheckResult
from infra_health.service_checks import check_http_endpoint, check_tcp_port
from infra_health.ssl_checks import check_ssl_certificate
from infra_health.system_checks import check_system


def run_checks(config: HealthConfig) -> list[CheckResult]:
    results = check_system(config.thresholds)
    results.extend(check_http_endpoint(check) for check in config.http_checks)
    results.extend(check_tcp_port(check) for check in config.tcp_checks)
    results.extend(
        check_ssl_certificate(check, config.thresholds.ssl_expiry_days_warn)
        for check in config.ssl_checks
    )
    return results

