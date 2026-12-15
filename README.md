## Projeto FastAPI | API DE TAREFAS

# Funcionalidades
- Listar todas as tarefas
- Criar novas tarefas
- Buscar tarefa por ID
- Atualizar tarefa existente
- Remover tarefa
- Tratamento de erro(404 - tarefa não encontrada)
- Documentação automática com Swagger

## Rotas de API

| Método |      Rota         |          Descrição       |
|__ _ ___|___ ____ ______ ___|________ ______ ______ ___|
| GET    |      /tarefas     | Listar todas as tarefas  |
| POST   |      /tarefas     | Criar uma nova tarefa    |
| GET    |      /tarefas{id} | Buscar uma tarefa pelo ID|
| PUT    |      /tarefas{id} | Atualiza uma tarefa      |
| DELETE |      /tarefas{id} | Remove uma tarefa        |

## Documentação swagger
# -Após execultar o projeto a documentação interativa da API estará disponivel em:

 http://localhost:80000/docs

## Iniciar server Uvicorn main: app --reload

## Configuração Inicial

# 1. Criar a pasta e abrir no VS Code

Abra o terminal e execute:

mkdir meu-projeto-fastapi
cd meu-projeto-fastapi && code .

## 2. Criar e ativar o ambiente virtual (venv)

# Windows (PowerShell):
python -m venv venv
.\venv\Scripts\activate


# Linux ou macOS:
python3 -m venv venv
source venv/bin/activate

# 3. Instalar o FastAPI e o Uvicorn. E com o ambiente virtual ativo, instale o framework e o servidor ASGI:

pip install fastapi "uvicorn[standard]"

## 4. Gerar o requirements.txt e o .gitignore

# Gerar requirements.txt:
pip freeze > requirements.txt

# Criar .gitignore (Windows PowerShell):
"venv/`n__pycache__/`n*.pyc`n.env" | Out-File -FilePath .gitignore -Encoding utf8

# Criar .gitignore (Linux / macOS / Git Bash):

printf "venv/\n__pycache__/\n*.pyc\n.env\n" > .gitignore


# Clonando o projeto (Para outros desenvolvedores)

pip install -r requirements.txt
