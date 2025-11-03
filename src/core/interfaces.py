from abc import ABC, abstractmethod
from typing import List, Optional
from .entities import Device, AnyDeskDevice, Ticket

class IDeviceRepository(ABC):
    @abstractmethod
    def find_by_hostname(self, hostname: str) -> Optional[Device]:
        pass
    
    @abstractmethod
    def find_by_user_email(self, email: str) -> Optional[Device]:
        pass
    
    @abstractmethod
    def save(self, device: Device) -> Device:
        pass
    
    @abstractmethod
    def find_all_active(self) -> List[Device]:
        pass

class IAnyDeskClient(ABC):
    @abstractmethod
    def get_all_devices(self) -> List[AnyDeskDevice]:
        pass

class IITSMClient(ABC):
    @abstractmethod
    def create_ticket(self, ticket_data: dict) -> Ticket:
        pass
    
    @abstractmethod
    def update_ticket_custom_field(self, ticket_id: str, field_name: str, value: str) -> bool:
        pass