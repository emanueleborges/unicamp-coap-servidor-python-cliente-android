from __future__ import annotations

from app.resources.base_resource import JsonResource
from app.services import environment_simulator


class TemperatureResource(JsonResource):
    def build_payload(self) -> dict:
        return environment_simulator.get_temperature()


class HumidityResource(JsonResource):
    def build_payload(self) -> dict:
        return environment_simulator.get_humidity()


class LightResource(JsonResource):
    def build_payload(self) -> dict:
        return environment_simulator.get_light()
