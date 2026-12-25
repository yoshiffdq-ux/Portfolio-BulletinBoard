from dataclasses import dataclass
from ..beans.session_bean import SessionBean
from ..beans.error_bean import ErrorBean


@dataclass
class LoginFormOut:
    user_name: str
    session: SessionBean
    error: ErrorBean
