from dataclasses import dataclass, field
from ..beans.thread_bean import ThreadBean
from ..beans.reply_bean import ReplyBean
from ..beans.session_bean import SessionBean
from ..beans.error_bean import ErrorBean


@dataclass
class ReplyListFormOut:
    thread: ThreadBean | None = None
    replies: list[ReplyBean] = field(default_factory=list)
    session: SessionBean = field(default_factory=SessionBean)
    error: ErrorBean = field(default_factory=ErrorBean)
