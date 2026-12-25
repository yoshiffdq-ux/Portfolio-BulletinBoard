from dataclasses import dataclass


@dataclass
class ErrorBean:
    message: str
    error_flag: int
