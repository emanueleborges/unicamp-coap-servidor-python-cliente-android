from __future__ import annotations

import random
from typing import Any

from app.utils.time_utils import local_now_iso


def get_temperature() -> dict[str, Any]:
    value = round(random.uniform(18.0, 32.0), 1)
    return {
        "resource": "/environment/random-temperature",
        "value": value,
        "unit": "°C",
        "timestamp": local_now_iso(),
    }


def get_humidity() -> dict[str, Any]:
    value = round(random.uniform(30.0, 85.0), 1)
    return {
        "resource": "/environment/random-humidity",
        "value": value,
        "unit": "%",
        "timestamp": local_now_iso(),
    }


def get_light() -> dict[str, Any]:
    value = round(random.uniform(50.0, 900.0), 1)
    return {
        "resource": "/environment/random-light",
        "value": value,
        "unit": "lux",
        "timestamp": local_now_iso(),
    }
