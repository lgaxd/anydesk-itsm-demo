# AnyDesk ITSM Demo

![Status do Projeto](https://img.shields.io/badge/Status-Em%20Desenvolvimento-yellow)
![Licença](https://img.shields.io/badge/Licença-MIT-green)
![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue)

⚠️ **AVISO: Este projeto está em desenvolvimento ativo e incompleto** ⚠️

## 📋 Sobre o Projeto

Este projeto é uma demonstração de integração entre o AnyDesk e um sistema ITSM (Information Technology Service Management). O objetivo é sincronizar informações entre sessões do AnyDesk e tickets em um sistema de gerenciamento de serviços de TI.

## 🚀 Funcionalidades Planejadas

- [ ] Sincronização automática de sessões AnyDesk
- [ ] Integração com sistema GLPI
- [ ] Gerenciamento de tickets automatizado
- [ ] Rastreamento de sessões remotas
- [ ] Armazenamento local de dados em SQLite

## 🛠️ Tecnologias Utilizadas

- Python 3.8+
- SQLite
- API AnyDesk
- API GLPI

## 📁 Estrutura do Projeto

```
src/
├── init_database.py      # Inicialização do banco de dados
├── main.py              # Ponto de entrada da aplicação
├── core/               
│   ├── entities.py      # Definição das entidades
│   └── interfaces.py    # Interfaces e contratos
├── infrastructure/
│   ├── external/
│   │   ├── anydesk_client.py  # Cliente API AnyDesk
│   │   └── glpi_client.py     # Cliente API GLPI
│   └── repositories/
│       └── sqlite_repository.py # Repositório SQLite
└── services/
    └── sync_service.py  # Serviço de sincronização
```

## ⚙️ Configuração do Ambiente

1. Clone o repositório
```bash
git clone [URL_DO_REPOSITORIO]
cd anydesk-itsm-demo
```

2. Crie um ambiente virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
.\venv\Scripts\activate  # Windows
```

3. Instale as dependências
```bash
pip install -r requirements.txt
```

## 🚧 Status do Desenvolvimento

Este projeto está atualmente em fase inicial de desenvolvimento. Muitas funcionalidades ainda estão sendo implementadas e a API pode sofrer alterações significativas.

### Em Desenvolvimento
- Estrutura básica do projeto
- Integração com API do AnyDesk
- Sistema de persistência de dados

### Próximos Passos
- Implementação da integração com GLPI
- Desenvolvimento de testes automatizados
- Documentação da API
- Interface de linha de comando

---