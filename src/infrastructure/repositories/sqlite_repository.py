import sqlite3
from typing import List, Optional
from datetime import datetime
from core.interfaces import IDeviceRepository
from core.entities import Device

class SQLiteDeviceRepository(IDeviceRepository):
    def __init__(self, db_path: str = "anydesk_itsm.db"):
        self.db_path = db_path
    
    def find_by_hostname(self, hostname: str) -> Optional[Device]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute(
                'SELECT * FROM devices WHERE hostname = ? AND is_active = 1',
                (hostname.upper(),)
            )
            
            row = cursor.fetchone()
            return self._row_to_device(row) if row else None
    
    def find_by_user_email(self, email: str) -> Optional[Device]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute(
                'SELECT * FROM devices WHERE user_email = ? AND is_active = 1',
                (email.lower(),)
            )
            
            row = cursor.fetchone()
            return self._row_to_device(row) if row else None
    
    def save(self, device: Device) -> Device:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            existing = self.find_by_hostname(device.hostname)
            
            if existing:
                cursor.execute('''
                UPDATE devices SET
                    user_email = ?, user_name = ?, department = ?,
                    anydesk_alias = ?, anydesk_id = ?, last_sync = ?, is_active = ?
                WHERE hostname = ?
                ''', (
                    device.user_email, device.user_name, device.department,
                    device.anydesk_alias, device.anydesk_id, device.last_sync, 
                    1 if device.is_active else 0, device.hostname
                ))
            else:
                cursor.execute('''
                INSERT INTO devices 
                (hostname, user_email, user_name, department, anydesk_alias, anydesk_id, last_sync, is_active)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    device.hostname, device.user_email, device.user_name, device.department,
                    device.anydesk_alias, device.anydesk_id, device.last_sync, 
                    1 if device.is_active else 0
                ))
            
            conn.commit()
            return device
    
    def find_all_active(self) -> List[Device]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM devices WHERE is_active = 1')
            rows = cursor.fetchall()
            return [self._row_to_device(row) for row in rows]
    
    def _row_to_device(self, row) -> Device:
        return Device(
            hostname=row['hostname'],
            user_email=row['user_email'],
            user_name=row['user_name'],
            department=row['department'],
            anydesk_alias=row['anydesk_alias'],
            anydesk_id=row['anydesk_id'],
            last_sync=datetime.fromisoformat(row['last_sync']) if row['last_sync'] else None,
            is_active=bool(row['is_active'])
        )