from datetime import datetime
from typing import List
from core.interfaces import IAnyDeskClient
from core.entities import AnyDeskDevice

class AnyDeskClient(IAnyDeskClient):
    def __init__(self, api_key: str = "demo_key"):
        self.api_key = api_key
    
    def get_all_devices(self) -> List[AnyDeskDevice]:
        # Mock data para demonstração
        return [
            AnyDeskDevice(
                id="12345",
                alias="NOTE-JOAO@ad",
                device_name="Joao-Laptop",
                last_seen=datetime.now()
            ),
            AnyDeskDevice(
                id="12346", 
                alias="PC-MARIA@ad",
                device_name="Maria-Desktop",
                last_seen=datetime.now()
            ),
            AnyDeskDevice(
                id="12347",
                alias="SERVER-TI01@ad", 
                device_name="Server-TI",
                last_seen=datetime.now()
            ),
            AnyDeskDevice(
                id="12348",
                alias="NOTE-PEDRO@ad",
                device_name="Pedro-Notebook",
                last_seen=datetime.now()
            )
        ]