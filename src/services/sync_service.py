from typing import List, Tuple
from core.interfaces import IDeviceRepository, IAnyDeskClient
from core.entities import Device, AnyDeskDevice
from datetime import datetime

class DeviceSyncService:
    def __init__(self, device_repository: IDeviceRepository, anydesk_client: IAnyDeskClient):
        self.device_repository = device_repository
        self.anydesk_client = anydesk_client
    
    def sync_devices(self) -> Tuple[List[Device], List[AnyDeskDevice]]:
        """Sincroniza dispositivos AnyDesk com base organizacional"""
        anydesk_devices = self.anydesk_client.get_all_devices()
        
        synced_devices = []
        unmatched_devices = []
        
        for anydesk_device in anydesk_devices:
            # Extrair hostname do alias (hostname@ad → hostname)
            hostname = self._extract_hostname_from_alias(anydesk_device.alias)
            
            # Buscar dispositivo na base
            organizational_device = self.device_repository.find_by_hostname(hostname)
            
            if organizational_device:
                # Atualizar com dados do AnyDesk
                organizational_device.anydesk_alias = anydesk_device.alias
                organizational_device.anydesk_id = anydesk_device.id
                organizational_device.last_sync = anydesk_device.last_seen
                
                saved_device = self.device_repository.save(organizational_device)
                synced_devices.append(saved_device)
            else:
                unmatched_devices.append(anydesk_device)
        
        return synced_devices, unmatched_devices
    
    def _extract_hostname_from_alias(self, alias: str) -> str:
        """Extrai hostname do alias AnyDesk (hostname@ad → hostname)"""
        if alias and '@ad' in alias:
            return alias.split('@ad')[0].strip().upper()
        return alias.upper() if alias else ""