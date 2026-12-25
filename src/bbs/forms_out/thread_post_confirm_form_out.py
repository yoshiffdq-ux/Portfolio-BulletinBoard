from dataclasses import dataclass
from ..beans.session_bean import SessionBean
from ..beans.error_bean import ErrorBean


@dataclass
class ThreadPostConfirmFormOut:
    title: str
    body: str
    session: SessionBean
    error: ErrorBean
