from __future__ import annotations

import asyncio

from aiocoap import Code, Message
from aiocoap.numbers.contentformat import ContentFormat
from aiocoap.resource import ObservableResource

from app import config
from app.services import system_metrics
from app.utils.json_encoder import dumps
from app.resources.base_resource import JsonResource


class CpuResource(ObservableResource):
    """CPU observável — clientes podem usar Observe (GET + Observe)."""

    def __init__(self) -> None:
        super().__init__()
        self._task: asyncio.Task | None = None

    def update_observation_count(self, count: int) -> None:
        if count and self._task is None:
            self._task = asyncio.create_task(self._notify_loop())
        elif not count and self._task is not None:
            self._task.cancel()
            self._task = None

    async def _notify_loop(self) -> None:
        try:
            while True:
                await asyncio.sleep(config.CPU_OBSERVE_INTERVAL)
                self.updated_state()
        except asyncio.CancelledError:
            return

    async def render_get(self, request: Message) -> Message:
        payload = dumps(system_metrics.get_cpu_data()).encode("utf-8")
        return Message(
            code=Code.CONTENT,
            payload=payload,
            content_format=int(ContentFormat.JSON),
        )


class MemoryResource(JsonResource):
    def build_payload(self) -> dict:
        return system_metrics.get_memory_data()


class DiskResource(JsonResource):
    def build_payload(self) -> dict:
        return system_metrics.get_disk_data()


class UptimeResource(JsonResource):
    def build_payload(self) -> dict:
        return system_metrics.get_uptime_data()


class TimeResource(JsonResource):
    def build_payload(self) -> dict:
        return system_metrics.get_time_data()


class HostnameResource(JsonResource):
    def build_payload(self) -> dict:
        return system_metrics.get_hostname_data()
