from __future__ import annotations

from unittest.mock import MagicMock, Mock, patch

from infra_health.config import SslCheck
from infra_health.models import Status
from infra_health.ssl_checks import check_ssl_certificate


@patch("infra_health.ssl_checks.socket.create_connection")
@patch("infra_health.ssl_checks.ssl.create_default_context")
def test_check_ssl_certificate_warns_when_expiry_is_close(
    mock_create_default_context: Mock,
    mock_create_connection: Mock,
):
    mock_socket = MagicMock()
    mock_create_connection.return_value.__enter__.return_value = mock_socket

    mock_tls_socket = MagicMock()
    mock_tls_socket.getpeercert.return_value = {"notAfter": "Jun 01 00:00:00 2026 GMT"}
    mock_context = MagicMock()
    mock_context.wrap_socket.return_value.__enter__.return_value = mock_tls_socket
    mock_create_default_context.return_value = mock_context

    result = check_ssl_certificate(SslCheck(name="TLS", host="example.com"), warn_days=365)

    assert result.status == Status.WARN
    assert result.details["host"] == "example.com"
