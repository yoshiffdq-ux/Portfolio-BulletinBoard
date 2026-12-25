from dataclasses import dataclass
from .thread_bean import ThreadBean


@dataclass
class ReplyBean:
    id: str
    body: str
    name: str
    thread: ThreadBean
    can_delete: bool
