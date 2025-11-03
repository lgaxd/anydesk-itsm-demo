from infrastructure.repositories.sqlite_repository import SQLiteDeviceRepository
from infrastructure.external.anydesk_client import AnyDeskClient
from infrastructure.external.glpi_client import GLPIClient
from services.sync_service import DeviceSyncService
from services.ticket_orchestrator import TicketOrchestrator
import init_database

def main():
    # Inicializar banco
    init_database.init_database()
    
    # Configurar dependências - MODO DEMO ATIVADO
    device_repo = SQLiteDeviceRepository()
    anydesk_client = AnyDeskClient()
    
    # GLPI em modo demo
    glpi_client = GLPIClient(
        base_url="http://localhost/glpi",
        app_token="demo_app_token", 
        user_token="demo_user_token",
        demo_mode=True
    )
    
    # Serviço de sincronização
    sync_service = DeviceSyncService(device_repo, anydesk_client)
    
    # Executar sincronização inicial
    print("🔄 Sincronizando dispositivos...")
    synced, unmatched = sync_service.sync_devices()
    print(f"✅ {len(synced)} dispositivos sincronizados:")
    for device in synced:
        print(f"   - {device.hostname} → {device.anydesk_alias}")
    
    if unmatched:
        print(f"⚠️  {len(unmatched)} dispositivos AnyDesk não mapeados:")
        for device in unmatched:
            print(f"   - {device.alias}")
    
    # Orchestrador de tickets
    orchestrator = TicketOrchestrator(device_repo, glpi_client, anydesk_client)
    
    # Testar diferentes cenários
    test_cases = [
        {
            "user_email": "joao.silva@empresa.com",  # ✅ REGISTRADO
            "subject": "Problema com acesso à internet", 
            "description": "Não consigo conectar na rede wifi"
        },
        {
            "user_email": "maria.santos@empresa.com",  # ✅ REGISTRADO  
            "subject": "Software não abre",
            "description": "O Excel não está abrindo os arquivos"
        },
        {
            "user_email": "pedro.oliveira@empresa.com",  # ❌ NÃO REGISTRADO (será identificado)
            "subject": "Problema de impressora",
            "description": "Não consigo imprimir documentos"
        },
        {
            "user_email": "usuario.novo@empresa.com",  # ❌ NÃO ENCONTRADO
            "subject": "Acesso negado ao sistema",
            "description": "Estou recebendo erro de acesso"
        }
    ]
    
    print("\n🎫 TESTANDO FLUXO DE TICKETS:")
    print("=" * 60)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📋 Caso de teste {i}:")
        print(f"   👤 Usuário: {test_case['user_email']}")
        print(f"   📝 Assunto: {test_case['subject']}")
        
        result = orchestrator.handle_support_request(
            test_case['user_email'],
            test_case['subject'], 
            test_case['description']
        )
        
        # Exibir resultados
        status_icons = {
            'success': '✅',
            'identified_via_interpretation': '🔍',
            'device_not_found': '❌'
        }
        
        icon = status_icons.get(result['status'], '📌')
        
        print(f"   {icon} Status: {result['status']}")
        print(f"   🎫 Ticket ID: {result.get('ticket_id', 'N/A')}")
        
        if result.get('anydesk_link'):
            print(f"   🔗 Link AnyDesk: {result['anydesk_link']}")
        
        if result.get('device_hostname'):
            print(f"   💻 Dispositivo: {result['device_hostname']}")
            
        print(f"   💬 Mensagem: {result['message']}")
        print("   " + "-" * 40)

if __name__ == "__main__":
    main()