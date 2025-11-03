# src/infrastructure/external/glpi_client.py
import requests
from core.interfaces import IITSMClient
from core.entities import Ticket

class GLPIClient(IITSMClient):
    def __init__(self, base_url: str, app_token: str, user_token: str):
        self.base_url = base_url.rstrip('/')
        self.app_token = app_token
        self.user_token = user_token
        self.session_token = None
    
    def _authenticate(self):
        """Autentica no GLPI e obtém session token"""
        if self.session_token:
            return self.session_token
            
        url = f"{self.base_url}/apirest.php/initSession"
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f"user_token {self.user_token}",
            'App-Token': self.app_token
        }
        
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        self.session_token = response.json()['session_token']
        return self.session_token
    
    def create_ticket(self, ticket_data: dict) -> Ticket:
        session_token = self._authenticate()
        
        url = f"{self.base_url}/apirest.php/Ticket"
        headers = {
            'Content-Type': 'application/json',
            'Session-Token': session_token,
            'App-Token': self.app_token
        }
        
        # Mapear para estrutura GLPI
        glpi_ticket = {
            'name': ticket_data['subject'],
            'content': ticket_data['description'],
            'type': 1,  # Incident
            '_users_id_requester': self._find_user_id(ticket_data['requester_email'])
        }
        
        response = requests.post(url, json=glpi_ticket, headers=headers)
        response.raise_for_status()
        
        ticket_response = response.json()
        return Ticket(
            id=str(ticket_response['id']),
            subject=ticket_response['name'],
            description=ticket_response['content'],
            requester_email=ticket_data['requester_email']
        )
    
    def update_ticket_custom_field(self, ticket_id: str, field_name: str, value: str) -> bool:
        session_token = self._authenticate()
        
        url = f"{self.base_url}/apirest.php/Ticket/{ticket_id}"
        headers = {
            'Content-Type': 'application/json',
            'Session-Token': session_token,
            'App-Token': self.app_token
        }
        
        update_data = {
            f'_{field_name}': value
        }
        
        response = requests.patch(url, json=update_data, headers=headers)
        return response.status_code == 200
    
    def _find_user_id(self, email: str) -> int:
        # Implementação simplificada - buscar usuário no GLPI
        # Retornar 2 como fallback (usuário genérico)
        return 2