from __future__ import annotations

from typing import Optional, Dict
from attrs import define, field

__ALL__ = ["SystemStatusResponse"]


@define(kw_only=True)
class SystemStatusResponse:
    ret_code: Optional[int] = field(default=0)
    message: Optional[str] = field(default="success")
    data: Optional[Dict] = field(factory=dict)
