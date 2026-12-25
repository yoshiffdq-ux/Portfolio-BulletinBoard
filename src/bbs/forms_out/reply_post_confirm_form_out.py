from dataclasses import dataclass
from ..beans.session_bean import SessionBean
from ..beans.error_bean import ErrorBean


@dataclass
class ReplyPostConfirmFormOut:
    content: str
    session: SessionBean
    error: ErrorBean
