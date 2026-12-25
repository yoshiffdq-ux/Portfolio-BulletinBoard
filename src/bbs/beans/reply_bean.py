from dataclasses import dataclass
from .thread_bean import ThreadBean


@dataclass
class ReplyBean:
    id: str
    number: int
    body: str
    name: str
    can_delete: bool
