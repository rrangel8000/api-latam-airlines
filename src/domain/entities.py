from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class User:
    id: Optional[int]
    username: str
    email: str
    first_name: str
    last_name: str
    role: str  
    active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None