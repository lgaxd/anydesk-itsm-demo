from infrastructure.repositories.sqlite_repository import SQLiteDeviceRepository
from infrastructure.external.anydesk_client import AnyDeskClient
from infrastructure.external.glpi_client import GLPIClient
from services.sync_service import DeviceSyncService
from core.entities import Device
import init_database

def main():
    """ # Inicializar banco
    init_database.init_database()
     """
    # Configurar dependências
    device_repo = SQLiteDeviceRepository()
    anydesk_client = AnyDeskClient()
    """ glpi_client = GLPIClient(
        base_url="http://localhost/glpi",
        app_token="your_app_token",
        user_token="your_user_token"
    ) """
    
    # Serviço de sincronização
    sync_service = DeviceSyncService(device_repo, anydesk_client)
    
    # Executar sincronização
    print("🔄 Sincronizando dispositivos...")
    synced, unmatched = sync_service.sync_devices()
    
    print(f"✅ {len(synced)} dispositivos sincronizados:")
    for device in synced:
        print(f"   - {device.hostname} → {device.anydesk_alias}")
    
    if unmatched:
        print(f"⚠️  {len(unmatched)} dispositivos não mapeados:")
        for device in unmatched:
            print(f"   - {device.alias}")
    
    """ # Exemplo: Criar ticket com link AnyDesk
    print("\n🎫 Exemplo de criação de ticket:")
    user_email = "joao.silva@empresa.com"
    user_device = device_repo.find_by_user_email(user_email)
    
    if user_device and user_device.anydesk_alias:
        anydesk_link = f"anydesk://{user_device.anydesk_alias}"
        
        ticket_data = {
            'subject': 'Problema com acesso à rede',
            'description': 'Não consigo acessar os arquivos de rede.',
            'requester_email': user_email
        }
        
        # Criar ticket no GLPI
        try:
            ticket = glpi_client.create_ticket(ticket_data)
            # Adicionar link AnyDesk como campo customizado
            glpi_client.update_ticket_custom_field(ticket.id, 'anydesk_link', anydesk_link)
            
            print(f"✅ Ticket criado: #{ticket.id}")
            print(f"🔗 Link AnyDesk: {anydesk_link}")
            
        except Exception as e:
            print(f"❌ Erro ao criar ticket: {e}") """

if __name__ == "__main__":
    main()