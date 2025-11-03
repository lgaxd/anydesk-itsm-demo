from typing import Optional, Dict, Any
from core.entities import Device, Ticket
from core.interfaces import IDeviceRepository, IITSMClient, IAnyDeskClient
from datetime import datetime

class TicketOrchestrator:
    def __init__(
        self, 
        device_repository: IDeviceRepository,
        itsm_client: IITSMClient,
        anydesk_client: IAnyDeskClient
    ):
        self.device_repository = device_repository
        self.itsm_client = itsm_client
        self.anydesk_client = anydesk_client
    
    def handle_support_request(self, user_email: str, subject: str, description: str) -> Dict[str, Any]:
        """
        Fluxo principal baseado no flowchart:
        1. Recebe solicitação do usuário
        2. Verifica se dispositivo está registrado
        3. Se NÃO: Executa método de interpretação
        4. Se SIM: Cria chamado no ITSM com link AnyDesk
        """
        
        # Verificar se dispositivo está registrado
        user_device = self.device_repository.find_by_user_email(user_email)
        
        if not user_device or not user_device.anydesk_alias:
            # NÃO registrado - Executar método de interpretação
            return self._handle_unregistered_device(user_email, subject, description)
        else:
            # SIM registrado - Criar chamado no ITSM
            return self._handle_registered_device(user_device, subject, description)
    
    def _handle_unregistered_device(self, user_email: str, subject: str, description: str) -> Dict[str, Any]:
        """Executa método de interpretação para dispositivo não registrado"""
        
        # Buscar dispositivo na base organizacional
        device = self.device_repository.find_by_user_email(user_email)
        
        if device:
            # Dispositivo encontrado na base, mas sem alias - gerar alias automaticamente
            anydesk_alias = f"{device.hostname}@ad"
            anydesk_link = f"anydesk://{anydesk_alias}"
            
            # Atualizar dispositivo com o alias gerado
            device.anydesk_alias = anydesk_alias
            device.last_sync = datetime.now()
            self.device_repository.save(device)
            
            # Criar ticket com informações do dispositivo
            enhanced_description = f"""
{description}

--- DISPOSITIVO IDENTIFICADO AUTOMATICAMENTE ---
• Hostname: {device.hostname}
• Alias AnyDesk: {anydesk_alias}
• Link acesso rápido: {anydesk_link}
• Identificado via: método de interpretação
            """
            
            ticket_data = {
                'subject': f"[DISPOSITIVO IDENTIFICADO] {subject}",
                'description': enhanced_description,
                'requester_email': user_email
            }
            
            ticket = self.itsm_client.create_ticket(ticket_data)
            
            return {
                'status': 'identified_via_interpretation',
                'ticket_id': ticket.id,
                'anydesk_link': anydesk_link,
                'device_hostname': device.hostname,
                'message': 'Dispositivo identificado via método de interpretação'
            }
        else:
            # Não foi possível identificar o dispositivo
            enhanced_description = f"""
{description}

--- ATENÇÃO: DISPOSITIVO NÃO IDENTIFICADO ---
• Não foi possível identificar o dispositivo do usuário {user_email}
• Técnico deverá solicitar informações do dispositivo ao usuário
• Verificar se dispositivo está cadastrado no AnyDesk
            """
            
            ticket_data = {
                'subject': f"[DISPOSITIVO NÃO IDENTIFICADO] {subject}",
                'description': enhanced_description,
                'requester_email': user_email
            }
            
            ticket = self.itsm_client.create_ticket(ticket_data)
            
            return {
                'status': 'device_not_found',
                'ticket_id': ticket.id,
                'anydesk_link': None,
                'message': 'Dispositivo não encontrado - necessária intervenção manual'
            }
    
    def _handle_registered_device(self, device: Device, subject: str, description: str) -> Dict[str, Any]:
        """Cria chamado no ITSM para dispositivo registrado"""
        
        anydesk_link = f"anydesk://{device.anydesk_alias}"
        
        # Adicionar informações do dispositivo na descrição
        enhanced_description = f"""
{description}

--- DADOS DO DISPOSITIVO ---
• Hostname: {device.hostname}
• Usuário: {device.user_name}
• Departamento: {device.department}
• Link acesso rápido: {anydesk_link}
        """
        
        ticket_data = {
            'subject': subject,
            'description': enhanced_description,
            'requester_email': device.user_email
        }
        
        # Criar ticket no ITSM
        ticket = self.itsm_client.create_ticket(ticket_data)
        
        # Adicionar link AnyDesk como campo customizado
        self.itsm_client.update_ticket_custom_field(
            ticket.id, 
            'anydesk_link', 
            anydesk_link
        )
        
        return {
            'status': 'success',
            'ticket_id': ticket.id,
            'anydesk_link': anydesk_link,
            'device_hostname': device.hostname,
            'message': 'Chamado criado com link AnyDesk automático'
        }