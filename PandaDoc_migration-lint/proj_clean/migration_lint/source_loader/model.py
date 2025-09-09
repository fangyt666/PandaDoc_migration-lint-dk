from dataclasses import dataclass
from typing import Optional

@dataclass
class SourceDiff:
    path: str
    old_path: str = ""
    diff: Optional[str] = None

    def __post_init__(self):
        if not self.old_path:
            self.old_path = self.path