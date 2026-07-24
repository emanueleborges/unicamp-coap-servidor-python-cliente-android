from __future__ import annotations

import asyncio
import socket

from aiocoap import Context, resource

from app import config
from app.resources.actuator_resources import LogActuator, MessageActuator
from app.resources.discovery import WellKnownCore
from app.resources.environment_resources import (
    HumidityResource,
    LightResource,
    TemperatureResource,
)
from app.resources.system_resources import (
    CpuResource,
    DiskResource,
    HostnameResource,
    MemoryResource,
    TimeResource,
    UptimeResource,
)
from app.utils.logger import setup_logger

logger = setup_logger("server")


def resolve_bind_host() -> str:
    if config.HOST:
        return config.HOST
    return _guess_lan_ip()


def _guess_lan_ip() -> str:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.connect(("8.8.8.8", 80))
        ip = sock.getsockname()[0]
        sock.close()
        return ip
    except OSError:
        return "127.0.0.1"


def build_site() -> resource.Site:
    site = resource.Site()
    site.add_resource([".well-known", "core"], WellKnownCore())
    site.add_resource(["system", "cpu"], CpuResource())
    site.add_resource(["system", "memory"], MemoryResource())
    site.add_resource(["system", "disk"], DiskResource())
    site.add_resource(["system", "uptime"], UptimeResource())
    site.add_resource(["system", "time"], TimeResource())
    site.add_resource(["system", "hostname"], HostnameResource())
    site.add_resource(["environment", "random-temperature"], TemperatureResource())
    site.add_resource(["environment", "random-humidity"], HumidityResource())
    site.add_resource(["environment", "random-light"], LightResource())
    site.add_resource(["actuators", "message"], MessageActuator())
    site.add_resource(["actuators", "log"], LogActuator())
    return site


async def start_server() -> None:
    bind_host = resolve_bind_host()
    logger.info("Inicializando servidor CoAP '%s'...", config.SERVER_NAME)
    site = build_site()
    await Context.create_server_context(site, bind=(bind_host, config.PORT))
    logger.info("Servidor CoAP ativo em coap://%s:%s", bind_host, config.PORT)
    logger.info("Recursos principais registrados.")
    logger.info("Use Ctrl+C para encerrar.")
    await asyncio.get_running_loop().create_future()
