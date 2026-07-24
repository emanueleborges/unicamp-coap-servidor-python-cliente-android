from __future__ import annotations

import json
from datetime import datetime
from typing import Any


class JsonEncoder(json.JSONEncoder):
    def default(self, obj: Any) -> Any:
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)


def dumps(data: Any) -> str:
    return json.dumps(data, cls=JsonEncoder, ensure_ascii=False)
