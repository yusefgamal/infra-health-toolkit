from __future__ import annotations

import socket
import ssl
from datetime import UTC, datetime
from typing import Any, cast

from infra_health.config import SslCheck
from infra_health.models import CheckResult, Status


def check_ssl_certificate(check: SslCheck, warn_days: int) -> CheckResult:
    context = ssl.create_default_context()
    try:
        connection = socket.create_connection(
            (check.host, check.port),
            timeout=check.timeout_seconds,
        )
        with connection as sock, context.wrap_socket(sock, server_hostname=check.host) as tls_sock:
            certificate = cast(dict[str, Any] | None, tls_sock.getpeercert())
    except OSError as error:
        return CheckResult(
            name=check.name,
            status=Status.FAIL,
            message=f"SSL connection failed: {error}",
            details={"host": check.host, "port": check.port, "error": str(error)},
        )

    if certificate is None:
        return CheckResult(
            name=check.name,
            status=Status.FAIL,
            message="Certificate details are missing",
            details={"host": check.host, "port": check.port},
        )

    not_after = certificate.get("notAfter")
    if not_after is None:
        return CheckResult(
            name=check.name,
            status=Status.FAIL,
            message="Certificate expiry date is missing",
            details={"host": check.host, "port": check.port},
        )

    expires_at = datetime.strptime(str(not_after), "%b %d %H:%M:%S %Y %Z").replace(tzinfo=UTC)
    days_remaining = (expires_at - datetime.now(UTC)).days
    status = Status.WARN if days_remaining <= warn_days else Status.PASS

    return CheckResult(
        name=check.name,
        status=status,
        message=f"Certificate expires in {days_remaining} day(s)",
        details={
            "host": check.host,
            "port": check.port,
            "expires_at": expires_at.isoformat(),
            "days_remaining": days_remaining,
            "warn_threshold_days": warn_days,
        },
    )
