from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml


@dataclass(frozen=True)
class Thresholds:
    cpu_percent_warn: float = 80.0
    memory_percent_warn: float = 85.0
    disk_percent_warn: float = 90.0
    ssl_expiry_days_warn: int = 30


@dataclass(frozen=True)
class HttpCheck:
    name: str
    url: str
    expected_status: int = 200
    timeout_seconds: float = 5.0


@dataclass(frozen=True)
class TcpCheck:
    name: str
    host: str
    port: int
    timeout_seconds: float = 5.0


@dataclass(frozen=True)
class SslCheck:
    name: str
    host: str
    port: int = 443
    timeout_seconds: float = 5.0


@dataclass(frozen=True)
class HealthConfig:
    thresholds: Thresholds = field(default_factory=Thresholds)
    http_checks: list[HttpCheck] = field(default_factory=list)
    tcp_checks: list[TcpCheck] = field(default_factory=list)
    ssl_checks: list[SslCheck] = field(default_factory=list)


def load_config(path: Path) -> HealthConfig:
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}

    thresholds = Thresholds(**raw.get("thresholds", {}))
    http_checks = [HttpCheck(**item) for item in raw.get("http_checks", [])]
    tcp_checks = [TcpCheck(**item) for item in raw.get("tcp_checks", [])]
    ssl_checks = [SslCheck(**item) for item in raw.get("ssl_checks", [])]

    return HealthConfig(
        thresholds=thresholds,
        http_checks=http_checks,
        tcp_checks=tcp_checks,
        ssl_checks=ssl_checks,
    )

