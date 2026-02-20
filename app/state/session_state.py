from dataclasses import dataclass
from typing import Optional

@dataclass
class SessionState:
    active_project: Optional[str] = None