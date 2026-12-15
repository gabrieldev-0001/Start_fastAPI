#Import do FastAPI
from fastapi import FastAPI, HTTPException
#Serve para definir o formato dos dados
from pydantic import BaseModel
#Ajudar na tipagem
from typing import List, Optional

#Criar API
app = FastAPI(title="API DE TAREFAS")

#Modelo de dados (O que a API espera receber e espera enviar)
class tarefa(BaseModel):
    id: Optional[int] = None
    titulo: str
    descricao: str
    concluida: bool = False


#Banco em memória
db_tarefas = []


