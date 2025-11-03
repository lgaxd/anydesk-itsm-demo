from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Device:
    hostname: str
    user_email: str
    user_name: Optional[str] = None
    department: Optional[str] = None
    anydesk_alias: Optional[str] = None
    anydesk_id: Optional[str] = None
    last_sync: Optional[datetime] = None
    is_active: bool = True

@dataclass
class AnyDeskDevice:
    id: str
    alias: str
    device_name: str
    last_seen: datetime

@dataclass
class Ticket:
    id: str
    subject: str
    description: str
    requester_email: str
    anydesk_link: Optional[str] = None