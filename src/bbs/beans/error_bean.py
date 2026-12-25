from dataclasses import dataclass


@dataclass
class ErrorBean:
    message: str = ""
    exists: bool = False
