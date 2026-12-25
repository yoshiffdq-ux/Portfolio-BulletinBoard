from dataclasses import dataclass
from ..beans.thread_bean import ThreadBean
from ..beans.reply_bean import ReplyBean
from ..beans.session_bean import SessionBean
from ..beans.error_bean import ErrorBean


@dataclass
class ReplyListFormOut:
    thread: ThreadBean
    replies: list[ReplyBean]
    session: SessionBean
    error: ErrorBean
