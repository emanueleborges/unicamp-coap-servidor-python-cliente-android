from __future__ import annotations

from aiocoap import Code, Message, resource
from aiocoap.numbers.contentformat import ContentFormat

from app.utils.json_encoder import dumps


class JsonResource(resource.Resource):
    """Recurso CoAP base que responde GET com JSON."""

    ct = ContentFormat.JSON

    async def render_get(self, request: Message) -> Message:
        payload = dumps(self.build_payload()).encode("utf-8")
        return Message(code=Code.CONTENT, payload=payload, content_format=int(self.ct))

    def build_payload(self) -> dict:
        raise NotImplementedError
