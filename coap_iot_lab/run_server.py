#!/usr/bin/env python3
"""Ponto de entrada do servidor CoAP IoT Lab."""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.server import start_server  # noqa: E402


def main() -> None:
    try:
        asyncio.run(start_server())
    except KeyboardInterrupt:
        print("\nServidor encerrado.")


if __name__ == "__main__":
    main()
