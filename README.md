# 🤖 VENVAPI Robot

### API REST para armazenamento e consulta de comandos associados a sequências binárias.

O **VENVAPI Robot** é uma API REST desenvolvida com Python, Django REST Framework e PostgreSQL. Seu objetivo é receber, armazenar e disponibilizar sequências binárias associadas a comandos de controle.

O projeto faz parte de uma atividade prática de desenvolvimento de APIs Web RESTful, com foco em integração entre backend e banco de dados relacional.

---

## 🎯 Objetivo

Desenvolver uma API capaz de:

- Receber sequências binárias representadas como texto.
- Associar cada sequência a um comando.
- Armazenar os registros em um banco de dados PostgreSQL.
- Consultar os registros armazenados por meio de requisições HTTP.

> **Exemplo:** a sequência `0101` pode estar associada ao comando `Ligar motor`.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação |
| Django | Framework backend |
| Django REST Framework | Construção da API REST |
| PostgreSQL | Banco de dados relacional |
| Psycopg | Conexão entre Python e PostgreSQL |
| python-dotenv | Gerenciamento de variáveis de ambiente |
| Git | Controle de versão |

---

## 🏗️ Estrutura do projeto

```text
vanvapi-robot/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── voz/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── .env.example
├── .gitignore
├── dados_iniciais.json
├── manage.py
├── requirements.txt
└── README.md
```

### Organização dos principais arquivos

- `config/settings.py`: configurações gerais do Django e conexão com o PostgreSQL.
- `config/urls.py`: roteamento principal da aplicação.
- `voz/models.py`: definição da estrutura da tabela no banco de dados.
- `voz/serializers.py`: conversão e validação dos dados entre objetos Python e JSON.
- `voz/views.py`: lógica responsável pelo processamento das requisições HTTP.
- `voz/urls.py`: rotas específicas da aplicação.
- `voz/migrations/`: histórico de alterações na estrutura do banco de dados.
- `dados_iniciais.json`: registros de exemplo exportados do banco.

---

## 🗄️ Modelagem do banco de dados

O projeto utiliza PostgreSQL para armazenar os dados.

### Tabela: `voz`

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | Integer | Identificador único do registro |
| `ruido` | Varchar(255) | Sequência binária representada como texto |
| `comando` | Varchar(255) | Comando associado à sequência |

### Exemplo de registro

| id | ruido | comando |
|---:|---|---|
| 1 | `0101` | Ligar motor |
| 2 | `0101` | Ligar motor |
| 3 | `0101010101010101` | ligar_luz |

**Observação:** o campo `ruido` utiliza texto (`CharField`) em vez de um tipo numérico. Isso preserva zeros à esquerda e permite armazenar sequências como `0101` sem alterar seu conteúdo.

---

## 🚀 Instalação e configuração

### 1. Pré-requisitos

Antes de começar, instale:

- Python
- PostgreSQL
- Git

### 2. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
```

Entre na pasta:

```bash
cd vanvapi-robot
```

### 3. Crie o ambiente virtual

```bash
python -m venv venv
```

Ative o ambiente:

**Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```powershell
venv\Scripts\activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Configure o PostgreSQL

Acesse o PostgreSQL:

```bash
sudo -u postgres psql
```

Crie o banco e o usuário:

```sql
CREATE DATABASE robot_db;

CREATE USER robot_user WITH PASSWORD 'SUA_SENHA';

GRANT ALL PRIVILEGES ON DATABASE robot_db TO robot_user;
```

Conecte-se ao banco:

```sql
\c robot_db
```

Conceda as permissões necessárias ao usuário:

```sql
GRANT USAGE, CREATE ON SCHEMA public TO robot_user;
```

Saia:

```sql
\q
```

### 6. Configure as variáveis de ambiente

Crie seu arquivo `.env` com base no exemplo:

```bash
cp .env.example .env
```

Edite o arquivo:

```bash
nano .env
```

Configure:

```env
DB_NAME=robot_db
DB_USER=robot_user
DB_PASSWORD=sua_senha
DB_HOST=localhost
DB_PORT=5432
```

**Importante:** nunca publique seu arquivo `.env`. Ele contém credenciais privadas. O repositório utiliza `.gitignore` para impedir seu versionamento.

### 7. Execute as migrations

```bash
python manage.py migrate
```

### 8. Inicie o servidor

```bash
python manage.py runserver
```

A API estará disponível em:

```text
http://127.0.0.1:8000/
```

---

## 🌐 Endpoints disponíveis

Atualmente, a API possui operações de criação e consulta de registros.

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/voz/` | Lista os registros armazenados |
| POST | `/voz/` | Insere um novo registro |

### 1. Consultar registros — GET

**Endpoint:**

```http
GET /voz/
```

Exemplo de resposta:

```json
[
    {
        "id": 1,
        "ruido": "0101",
        "comando": "Ligar motor"
    },
    {
        "id": 2,
        "ruido": "0101",
        "comando": "Ligar motor"
    }
]
```

### 2. Inserir registro — POST

**Endpoint:**

```http
POST /voz/
```

**Content-Type:**

```http
application/json
```

Corpo da requisição:

```json
{
    "ruido": "01010101",
    "comando": "ligar_luz"
}
```

Exemplo de resposta:

```json
{
    "id": 4,
    "ruido": "01010101",
    "comando": "ligar_luz"
}
```

O identificador é gerado automaticamente pelo banco de dados.

---

## 📦 Dados de exemplo

O projeto disponibiliza o arquivo `dados_iniciais.json`, contendo registros de exemplo exportados do banco de dados.

Para importar os registros:

```bash
python manage.py loaddata dados_iniciais.json
```

**Atenção:** execute a importação em um banco preparado para receber esses dados. Se os mesmos registros já existirem, poderá ocorrer conflito de chave primária.

---

## 🔍 Verificações

Para verificar a configuração do Django:

```bash
python manage.py check
```

Para visualizar o estado das migrations:

```bash
python manage.py showmigrations
```

---

## 📌 Escopo atual

Funcionalidades implementadas:

- [x] Configuração do Django.
- [x] Integração com PostgreSQL.
- [x] Modelagem da tabela `voz`.
- [x] Serialização dos dados.
- [x] Endpoint para inserção de registros.
- [x] Endpoint para consulta de registros.
- [x] Exportação de dados de exemplo.
- [x] Configuração de variáveis de ambiente.

Funcionalidades fora do escopo atual:

- [ ] Atualização de registros (PUT/PATCH).
- [ ] Exclusão de registros (DELETE).
- [ ] Autenticação e autorização.
- [ ] Testes automatizados da API.
- [ ] Integração com um dispositivo físico de captura de áudio.

---

## 👨‍💻 Autor

**Victor Merencio**

Estudante de Desenvolvimento de Sistemas, com interesse em desenvolvimento backend, arquitetura de APIs, redes de computadores e cibersegurança.

GitHub: [@victor-sysdev](https://github.com/victor-sysdev)

---

<p align="center">
  Desenvolvido com Python, Django REST Framework e PostgreSQL.
</p>