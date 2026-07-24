from __future__ import annotations

from typing import Optional

from app.utils.logger import setup_logger
from app.utils.time_utils import local_now_iso

logger = setup_logger("actuators.message")

_last_message: Optional[str] = None
_last_timestamp: Optional[str] = None


def display_message(text: str) -> dict:
    global _last_message, _last_timestamp
    _last_message = text.strip()
    _last_timestamp = local_now_iso()
    banner = f"\n{'=' * 60}\n[TELA REMOTA] {_last_message}\n{'=' * 60}\n"
    print(banner, flush=True)
    logger.info("Mensagem exibida na tela: %s", _last_message)
    return {
        "status": "ok",
        "displayed": _last_message,
        "timestamp": _last_timestamp,
    }


def get_last_message() -> dict:
    return {
        "displayed": _last_message,
        "timestamp": _last_timestamp,
    }
