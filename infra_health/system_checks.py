from __future__ import annotations

import platform
from datetime import datetime

import psutil

from infra_health.config import Thresholds
from infra_health.models import CheckResult, Status


def check_system(thresholds: Thresholds) -> list[CheckResult]:
    cpu_percent = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    boot_time = datetime.fromtimestamp(psutil.boot_time()).isoformat()

    return [
        CheckResult(
            name="CPU usage",
            status=Status.WARN if cpu_percent >= thresholds.cpu_percent_warn else Status.PASS,
            message=f"CPU usage is {cpu_percent:.1f}%",
            details={"percent": cpu_percent, "warn_threshold": thresholds.cpu_percent_warn},
        ),
        CheckResult(
            name="Memory usage",
            status=Status.WARN if memory.percent >= thresholds.memory_percent_warn else Status.PASS,
            message=f"Memory usage is {memory.percent:.1f}%",
            details={"percent": memory.percent, "warn_threshold": thresholds.memory_percent_warn},
        ),
        CheckResult(
            name="Disk usage",
            status=Status.WARN if disk.percent >= thresholds.disk_percent_warn else Status.PASS,
            message=f"Disk usage is {disk.percent:.1f}%",
            details={"percent": disk.percent, "warn_threshold": thresholds.disk_percent_warn},
        ),
        CheckResult(
            name="Host info",
            status=Status.PASS,
            message=f"{platform.node()} running {platform.system()}",
            details={
                "hostname": platform.node(),
                "platform": platform.platform(),
                "python_version": platform.python_version(),
                "boot_time": boot_time,
            },
        ),
    ]

