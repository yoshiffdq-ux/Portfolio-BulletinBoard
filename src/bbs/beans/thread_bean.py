from dataclasses import dataclass
from datetime import datetime


@dataclass
class ThreadBean:
    id: str
    title: str
    name: str
    updated_dtm: datetime
    can_delete: bool
