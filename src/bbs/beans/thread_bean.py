from dataclasses import dataclass
from datetime import datetime


@dataclass
class ThreadBean:
    thread_id: str
    title: str
    user_name: str
    updated_dtm: datetime
    can_delete: bool
