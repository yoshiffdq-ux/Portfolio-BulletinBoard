from dataclasses import dataclass
from .user_bean import UserBean


@dataclass
class SessionBean:
    user: UserBean | None = None
    exists: bool = False
