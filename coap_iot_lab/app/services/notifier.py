from __future__ import annotations

from pathlib import Path

from app import config
from app.utils.logger import setup_logger
from app.utils.time_utils import local_now_iso

logger = setup_logger("actuators.log")


def append_log(text: str) -> dict:
    Path(config.LOG_DIR).mkdir(parents=True, exist_ok=True)
    line = f"{local_now_iso()} | ACTUATOR | {text.strip()}\n"
    path = Path(config.LOG_DIR) / "actuator.log"
    with path.open("a", encoding="utf-8") as fh:
        fh.write(line)
    logger.info("Log registrado: %s", text.strip())
    return {
        "status": "ok",
        "logged": text.strip(),
        "file": str(path),
        "timestamp": local_now_iso(),
    }
