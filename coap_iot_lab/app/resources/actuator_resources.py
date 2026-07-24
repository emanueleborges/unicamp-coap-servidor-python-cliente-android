from __future__ import annotations

from aiocoap import Code, Message
from aiocoap.numbers.contentformat import ContentFormat
from aiocoap.resource import Resource

from app.services import message_display
from app.services.notifier import append_log
from app.utils.json_encoder import dumps


class MessageActuator(Resource):
    """POST texto → exibe mensagem no terminal do servidor."""

    async def render_get(self, request: Message) -> Message:
        payload = dumps(message_display.get_last_message()).encode("utf-8")
        return Message(
            code=Code.CONTENT,
            payload=payload,
            content_format=int(ContentFormat.JSON),
        )

    async def render_post(self, request: Message) -> Message:
        text = (request.payload or b"").decode("utf-8", errors="replace").strip()
        if not text:
            return Message(code=Code.BAD_REQUEST, payload=b"empty message")
        result = message_display.display_message(text)
        return Message(
            code=Code.CHANGED,
            payload=dumps(result).encode("utf-8"),
            content_format=int(ContentFormat.JSON),
        )


class LogActuator(Resource):
    """POST texto → grava em logs/actuator.log."""

    async def render_post(self, request: Message) -> Message:
        text = (request.payload or b"").decode("utf-8", errors="replace").strip()
        if not text:
            return Message(code=Code.BAD_REQUEST, payload=b"empty log")
        result = append_log(text)
        return Message(
            code=Code.CHANGED,
            payload=dumps(result).encode("utf-8"),
            content_format=int(ContentFormat.JSON),
        )
