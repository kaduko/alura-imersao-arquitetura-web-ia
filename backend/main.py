from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

# Cria a instância principal da aplicação FastAPI
app = FastAPI()

# Define o caminho absoluto da pasta de imagens para garantir que o servidor
# encontre a pasta independente de onde for executado
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")

# Configura e "monta" a pasta de imagens estáticas no endpoint /imgs
app.mount("/imgs", StaticFiles(directory=PASTA_IMAGENS), name="imgs")

# Lista de figurinhas cadastradas
figurinhas = [
    {
        "id": 1,
        "nome": "Alan Turing",
        "categoria": "IA",
        "imagem_url": "/imgs/01-alan-turing.jpg"
    },
    {
        "id": 2,
        "nome": "John McCarthy",
        "categoria": "IA",
        "imagem_url": "/imgs/02-john-mccarthy.jpg"
    }
]

# Define o endpoint do tipo GET para o caminho raiz ("/")
@app.get("/")
def hello_world():
    # Retorna o JSON com a mensagem de boas-vindas
    return {"mensagem": "Olá, mundo! 🌍"}

# Endpoint GET "/figurinhas" que retorna a lista completa de figurinhas
@app.get("/figurinhas")
def listar_figurinhas():
    # Retorna a lista de figurinhas cadastradas
    return figurinhas
