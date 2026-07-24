from __future__ import annotations

import platform
import time
from typing import Any

import psutil

from app.utils.time_utils import format_uptime, local_now_iso, utc_now_iso


def get_cpu_data() -> dict[str, Any]:
    percent = psutil.cpu_percent(interval=0.2)
    try:
        logical = psutil.cpu_count(logical=True)
        physical = psutil.cpu_count(logical=False)
    except Exception:
        logical = None
        physical = None
    return {
        "resource": "/system/cpu",
        "percent": percent,
        "count_logical": logical,
        "count_physical": physical,
        "unit": "%",
        "timestamp": local_now_iso(),
    }


def get_memory_data() -> dict[str, Any]:
    mem = psutil.virtual_memory()
    return {
        "resource": "/system/memory",
        "total_mb": round(mem.total / (1024 * 1024), 2),
        "available_mb": round(mem.available / (1024 * 1024), 2),
        "used_mb": round(mem.used / (1024 * 1024), 2),
        "percent": mem.percent,
        "timestamp": local_now_iso(),
    }


def get_disk_data() -> dict[str, Any]:
    disk = psutil.disk_usage("/")
    return {
        "resource": "/system/disk",
        "total_gb": round(disk.total / (1024 ** 3), 2),
        "used_gb": round(disk.used / (1024 ** 3), 2),
        "free_gb": round(disk.free / (1024 ** 3), 2),
        "percent": disk.percent,
        "timestamp": local_now_iso(),
    }


def get_uptime_data() -> dict[str, Any]:
    boot = psutil.boot_time()
    uptime = time.time() - boot
    return {
        "resource": "/system/uptime",
        "boot_timestamp": boot,
        "uptime_seconds": round(uptime, 1),
        "uptime_human": format_uptime(uptime),
        "timestamp": local_now_iso(),
    }


def get_time_data() -> dict[str, Any]:
    return {
        "resource": "/system/time",
        "local": local_now_iso(),
        "utc": utc_now_iso(),
        "epoch": time.time(),
    }


def get_hostname_data() -> dict[str, Any]:
    return {
        "resource": "/system/hostname",
        "hostname": platform.node(),
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "timestamp": local_now_iso(),
    }
