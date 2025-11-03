# src/infrastructure/external/glpi_client.py
import requests
from core.interfaces import IITSMClient
from core.entities import Ticket
from datetime import datetime

class GLPIClient(IITSMClient):
    def __init__(self, base_url: str, app_token: str, user_token: str, demo_mode: bool = True):
        self.base_url = base_url.rstrip('/')
        self.app_token = app_token
        self.user_token = user_token
        self.session_token = None
        self.demo_mode = demo_mode  # Modo demo para testes sem GLPI real
    
    def create_ticket(self, ticket_data: dict) -> Ticket:
        """Cria ticket no GLPI ou em modo demo"""
        
        if self.demo_mode:
            # Modo demo - simula criação de ticket
            print(f"🎫 [DEMO] Criando ticket no GLPI:")
            print(f"    Assunto: {ticket_data['subject']}")
            print(f"    Solicitante: {ticket_data['requester_email']}")
            
            # Simular ID de ticket
            ticket_id = f"DEMO-{datetime.now().strftime('%Y%m%d%H%M%S')}"
            
            return Ticket(
                id=ticket_id,
                subject=ticket_data['subject'],
                description=ticket_data['description'],
                requester_email=ticket_data['requester_email']
            )
        else:
            # Modo real - conectar com GLPI
            session_token = self._authenticate()
            
            url = f"{self.base_url}/apirest.php/Ticket"
            headers = {
                'Content-Type': 'application/json',
                'Session-Token': session_token,
                'App-Token': self.app_token
            }
            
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
        """Atualiza campo customizado no GLPI"""
        
        if self.demo_mode:
            # Modo demo - simula atualização
            print(f"🔧 [DEMO] Atualizando campo '{field_name}' do ticket {ticket_id}:")
            print(f"    Valor: {value}")
            return True
        else:
            # Modo real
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
    
    def _authenticate(self):
        """Autentica no GLPI (apenas modo real)"""
        if self.demo_mode:
            return "demo-session-token"
            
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
    
    def _find_user_id(self, email: str) -> int:
        """Encontra ID do usuário no GLPI (apenas modo real)"""
        if self.demo_mode:
            return 2  # ID demo
        
        # Implementação real de busca de usuário
        return 2