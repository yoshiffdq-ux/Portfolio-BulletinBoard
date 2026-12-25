from dataclasses import dataclass
from ..beans.thread_bean import ThreadBean
from ..beans.session_bean import SessionBean
from ..beans.error_bean import ErrorBean


@dataclass
class ThreadListFormOut:
    threads: list[ThreadBean]
    session: SessionBean
    error: ErrorBean
