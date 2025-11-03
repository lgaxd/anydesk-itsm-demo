import sqlite3

def init_database(db_path: str = "anydesk_itsm.db"):
    """Inicializa o banco SQLite com dados de exemplo"""
    
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        
        # Criar tabela de dispositivos
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS devices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hostname TEXT UNIQUE NOT NULL,
            user_email TEXT NOT NULL,
            user_name TEXT,
            department TEXT,
            anydesk_alias TEXT,
            anydesk_id TEXT,
            last_sync TIMESTAMP,
            is_active BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # Inserir dados de exemplo - hostnames correspondem aos aliases AnyDesk
        sample_devices = [
            # Dispositivos REGISTRADOS (com alias do AnyDesk)
            ('NOTE-JOAO', 'joao.silva@empresa.com', 'João Silva', 'TI', 'NOTE-JOAO@ad', '12345'),
            ('PC-MARIA', 'maria.santos@empresa.com', 'Maria Santos', 'RH', 'PC-MARIA@ad', '12346'),
            
            # Dispositivos NÃO REGISTRADOS (sem alias - serão identificados via interpretação)
            ('NOTE-PEDRO', 'pedro.oliveira@empresa.com', 'Pedro Oliveira', 'Vendas', None, None),
            ('PC-CARLOS', 'carlos.pereira@empresa.com', 'Carlos Pereira', 'Financeiro', None, None),
        ]
        
        for hostname, email, name, department, alias, anydesk_id in sample_devices:
            cursor.execute('''
            INSERT OR REPLACE INTO devices 
            (hostname, user_email, user_name, department, anydesk_alias, anydesk_id, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (hostname, email, name, department, alias, anydesk_id, 1))
        
        conn.commit()
        print(f"✅ Banco de dados inicializado em: {db_path}")
        print("📋 Dispositivos cadastrados:")
        
        cursor.execute('SELECT hostname, user_email, anydesk_alias FROM devices WHERE is_active = 1')
        for row in cursor.fetchall():
            status = "✅ REGISTRADO" if row[2] else "❌ NÃO REGISTRADO"
            print(f"   - {row[0]} → {row[1]} [{status}]")

if __name__ == "__main__":
    init_database()