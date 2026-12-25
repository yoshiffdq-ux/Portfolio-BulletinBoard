from dataclasses import dataclass, field
from ..beans.thread_bean import ThreadBean
from ..beans.session_bean import SessionBean
from ..beans.error_bean import ErrorBean



@dataclass
class ThreadListFormOut:
    threads: list[ThreadBean] = field(default_factory=list)
    session: SessionBean = field(default_factory=SessionBean)
    error: ErrorBean = field(default_factory=ErrorBean)
