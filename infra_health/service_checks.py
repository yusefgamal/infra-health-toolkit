from __future__ import annotations

import socket
import time
import urllib.error
import urllib.request

from infra_health.config import HttpCheck, TcpCheck
from infra_health.models import CheckResult, Status


def check_http_endpoint(check: HttpCheck) -> CheckResult:
    started = time.perf_counter()
    try:
        response = urllib.request.urlopen(check.url, timeout=check.timeout_seconds)
        latency_ms = round((time.perf_counter() - started) * 1000, 2)
        status_code = response.status
    except urllib.error.URLError as error:
        return CheckResult(
            name=check.name,
            status=Status.FAIL,
            message=f"HTTP check failed: {error.reason}",
            details={"url": check.url, "error": str(error.reason)},
        )

    status = Status.PASS if status_code == check.expected_status else Status.FAIL
    return CheckResult(
        name=check.name,
        status=status,
        message=f"HTTP {status_code} in {latency_ms} ms",
        details={
            "url": check.url,
            "expected_status": check.expected_status,
            "actual_status": status_code,
            "latency_ms": latency_ms,
        },
    )


def check_tcp_port(check: TcpCheck) -> CheckResult:
    started = time.perf_counter()
    try:
        with socket.create_connection((check.host, check.port), timeout=check.timeout_seconds):
            latency_ms = round((time.perf_counter() - started) * 1000, 2)
    except OSError as error:
        return CheckResult(
            name=check.name,
            status=Status.FAIL,
            message=f"TCP connection failed: {error}",
            details={"host": check.host, "port": check.port, "error": str(error)},
        )

    return CheckResult(
        name=check.name,
        status=Status.PASS,
        message=f"TCP port reachable in {latency_ms} ms",
        details={"host": check.host, "port": check.port, "latency_ms": latency_ms},
    )

