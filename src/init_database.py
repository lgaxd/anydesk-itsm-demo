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
        
        # Inserir dados de exemplo
        sample_devices = [
            ('NOTE-JOAO', 'joao.silva@empresa.com', 'João Silva', 'TI'),
            ('PC-MARIA', 'maria.santos@empresa.com', 'Maria Santos', 'RH'),
            ('SERVER-TI01', 'suporte@empresa.com', 'Suporte TI', 'TI'),
            ('NOTE-PEDRO', 'pedro.oliveira@empresa.com', 'Pedro Oliveira', 'Vendas'),
        ]
        
        for hostname, email, name, department in sample_devices:
            cursor.execute('''
            INSERT OR IGNORE INTO devices 
            (hostname, user_email, user_name, department, is_active)
            VALUES (?, ?, ?, ?, ?)
            ''', (hostname, email, name, department, 1))
        
        conn.commit()
        print(f"✅ Banco de dados inicializado em: {db_path}")
        print("📋 Dispositivos cadastrados:")
        
        cursor.execute('SELECT hostname, user_email FROM devices WHERE is_active = 1')
        for row in cursor.fetchall():
            print(f"   - {row[0]} → {row[1]}")

if __name__ == "__main__":
    init_database()