from __future__ import annotations

from unittest.mock import Mock, patch

from infra_health.config import HttpCheck, TcpCheck
from infra_health.models import Status
from infra_health.service_checks import check_http_endpoint, check_tcp_port


@patch("infra_health.service_checks.urllib.request.urlopen")
def test_check_http_endpoint_passes_for_expected_status(mock_urlopen: Mock):
    response = Mock()
    response.status = 200
    mock_urlopen.return_value = response

    result = check_http_endpoint(HttpCheck(name="App", url="https://example.com"))

    assert result.status == Status.PASS
    assert result.details["actual_status"] == 200


@patch("infra_health.service_checks.socket.create_connection")
def test_check_tcp_port_passes_when_connection_opens(mock_create_connection: Mock):
    mock_create_connection.return_value.__enter__.return_value = object()

    result = check_tcp_port(TcpCheck(name="HTTPS", host="example.com", port=443))

    assert result.status == Status.PASS
    assert result.details["port"] == 443

