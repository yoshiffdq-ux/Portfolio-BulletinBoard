from dataclasses import dataclass
from .user_bean import UserBean


@dataclass
class SessionBean:
    user: UserBean
    exists: int
