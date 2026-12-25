from dataclasses import dataclass
from .thread_bean import ThreadBean


@dataclass
class ReplyBean:
    reply_id: str
    content: str
    user_name: str
    thread: ThreadBean
    can_delete: bool
