from __future__ import annotations

from aiocoap import resource

from app import config


def link_format_entry(path: str, title: str, rt: str, obs: bool = False) -> str:
    attrs = [f'<{path}>', f'title="{title}"', f'rt="{rt}"', "ct=50"]
    if obs:
        attrs.append("obs")
    return ";".join(attrs)


class WellKnownCore(resource.Resource):
    """Descoberta de recursos CoAP: /.well-known/core"""

    async def render_get(self, request):
        from aiocoap import Code, Message
        from aiocoap.numbers.contentformat import ContentFormat

        links = [
            link_format_entry("/.well-known/core", "Resource discovery", "core.rd"),
            link_format_entry("/system/cpu", "CPU usage", "sensor.cpu", obs=True),
            link_format_entry("/system/memory", "Memory usage", "sensor.memory"),
            link_format_entry("/system/disk", "Disk usage", "sensor.disk"),
            link_format_entry("/system/uptime", "System uptime", "sensor.uptime"),
            link_format_entry("/system/time", "System time", "sensor.time"),
            link_format_entry("/system/hostname", "Hostname", "sensor.hostname"),
            link_format_entry(
                "/environment/random-temperature",
                "Simulated temperature",
                "sensor.temperature",
            ),
            link_format_entry(
                "/environment/random-humidity",
                "Simulated humidity",
                "sensor.humidity",
            ),
            link_format_entry(
                "/environment/random-light",
                "Simulated light",
                "sensor.light",
            ),
            link_format_entry("/actuators/message", "Display message", "actuator.message"),
            link_format_entry("/actuators/log", "Append log", "actuator.log"),
        ]
        payload = (",".join(links) + f';if="{config.SERVER_NAME}"').encode("utf-8")
        return Message(
            code=Code.CONTENT,
            payload=payload,
            content_format=int(ContentFormat.LINKFORMAT),
        )
