from dataclasses import dataclass
from typing import Optional


@dataclass
class Developer:
    developer_id: int
    name: str
    link: str
    is_branded: bool
    hex_color: Optional[str]
    logo: Optional[str]
