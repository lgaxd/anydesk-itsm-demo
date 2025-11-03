# src/infrastructure/external/anydesk_client.py
from datetime import datetime
from typing import List
from core.interfaces import IAnyDeskClient
from core.entities import AnyDeskDevice

class AnyDeskClient(IAnyDeskClient):
    def __init__(self, api_key: str = "demo_key"):
        self.api_key = api_key
    
    def get_all_devices(self) -> List[AnyDeskDevice]:
        # Mock data com aliases no formato hostname@ad
        return [
            AnyDeskDevice(
                id="12345",
                alias="NOTE-JOAO@ad",  # hostname: NOTE-JOAO
                device_name="Joao-Laptop",
                last_seen=datetime.now()
            ),
            AnyDeskDevice(
                id="12346", 
                alias="PC-MARIA@ad",  # hostname: PC-MARIA
                device_name="Maria-Desktop", 
                last_seen=datetime.now()
            ),
            AnyDeskDevice(
                id="12347",
                alias="SERVER-TI01@ad",  # hostname: SERVER-TI01
                device_name="Server-TI",
                last_seen=datetime.now()
            )
        ]