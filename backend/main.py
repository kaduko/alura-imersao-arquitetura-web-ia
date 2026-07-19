from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os
import glob

# Cria a instância principal da aplicação FastAPI
app = FastAPI()

# 1. Configure o middleware CORS para aceitar requisições de qualquer origem
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Defina caminhos absolutos para a pasta de imagens
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")

# 3. Crie uma lista chamada `figurinhas` com as 30 figurinhas
# O imagem_url deve apontar para "/figurinhas/{id}/imagem"
# Deixe ativas apenas as figurinhas cujas imagens existem na pasta figurinhas/ deste projeto
figurinhas = [
    {"id": 1, "nome": "Alan Turing", "categoria": "IA", "imagem_url": "/figurinhas/1/imagem"},
    {"id": 2, "nome": "John McCarthy", "categoria": "IA", "imagem_url": "/figurinhas/2/imagem"},
    {"id": 3, "nome": "Sam Altman", "categoria": "IA", "imagem_url": "/figurinhas/3/imagem"},
    {"id": 4, "nome": "Geoffrey Hinton", "categoria": "IA", "imagem_url": "/figurinhas/4/imagem"},
    {"id": 5, "nome": "Yann LeCun", "categoria": "IA", "imagem_url": "/figurinhas/5/imagem"},
    {"id": 6, "nome": "Guido van Rossum", "categoria": "Dev", "imagem_url": "/figurinhas/6/imagem"},
    {"id": 7, "nome": "Tim Berners-Lee", "categoria": "Dev", "imagem_url": "/figurinhas/7/imagem"},
    {"id": 8, "nome": "Ray Kurzweil", "categoria": "IA", "imagem_url": "/figurinhas/8/imagem"},
    {"id": 9, "nome": "Travis Oliphant", "categoria": "Dev", "imagem_url": "/figurinhas/9/imagem"},
    {"id": 10, "nome": "Wes McKinney", "categoria": "Dev", "imagem_url": "/figurinhas/10/imagem"},
    {"id": 11, "nome": "Edgar F. Codd", "categoria": "Dev", "imagem_url": "/figurinhas/11/imagem"},
    {"id": 12, "nome": "Larry Page", "categoria": "Dev", "imagem_url": "/figurinhas/12/imagem"},
    {"id": 13, "nome": "Michael Stonebraker", "categoria": "Dev", "imagem_url": "/figurinhas/13/imagem"},
    {"id": 14, "nome": "Salvatore Sanfilippo", "categoria": "Dev", "imagem_url": "/figurinhas/14/imagem"},
    {"id": 15, "nome": "Eliot Horowitz", "categoria": "Dev", "imagem_url": "/figurinhas/15/imagem"},
    {"id": 16, "nome": "Linus Torvalds", "categoria": "Dev", "imagem_url": "/figurinhas/16/imagem"},
    {"id": 17, "nome": "Dennis Ritchie", "categoria": "Dev", "imagem_url": "/figurinhas/17/imagem"},
    {"id": 18, "nome": "Richard Stallman", "categoria": "Dev", "imagem_url": "/figurinhas/18/imagem"},
    {"id": 19, "nome": "Bill Gates", "categoria": "Dev", "imagem_url": "/figurinhas/19/imagem"},
    {"id": 20, "nome": "Steve Jobs", "categoria": "Dev", "imagem_url": "/figurinhas/20/imagem"},
    {"id": 21, "nome": "Paulo Silveira", "categoria": "Alura", "imagem_url": "/figurinhas/21/imagem"},
    {"id": 22, "nome": "Guilherme Silveira", "categoria": "Alura", "imagem_url": "/figurinhas/22/imagem"},
    {"id": 23, "nome": "Gus", "categoria": "Alura", "imagem_url": "/figurinhas/23/imagem"},
    {"id": 24, "nome": "Maurício Aniche", "categoria": "Alura", "imagem_url": "/figurinhas/24/imagem"},
    {"id": 25, "nome": "André Bessa", "categoria": "Alura", "imagem_url": "/figurinhas/25/imagem"},
    {"id": 26, "nome": "Guilherme Lima", "categoria": "Alura", "imagem_url": "/figurinhas/26/imagem"},
    {"id": 27, "nome": "Gi", "categoria": "Alura", "imagem_url": "/figurinhas/27/imagem"},
    {"id": 28, "nome": "Vinicius Dias", "categoria": "Alura", "imagem_url": "/figurinhas/28/imagem"},
    {"id": 29, "nome": "Rafa Ballerini", "categoria": "Alura", "imagem_url": "/figurinhas/29/imagem"},
    # {"id": 30, "nome": "Luri", "categoria": "Alura", "imagem_url": "/figurinhas/30/imagem"},
]

# Rota raiz opcional para testar o servidor
@app.get("/")
def hello_world():
    return {"mensagem": "Olá, mundo! 🌍 Servidor do Álbum de Figurinhas está ativo."}

# 4. Crie o endpoint GET "/figurinhas" que retorna a lista
@app.get("/figurinhas")
def listar_figurinhas():
    return figurinhas

# 5. Crie o endpoint GET "/figurinhas/{id}/imagem"
@app.get("/figurinhas/{id}/imagem")
def obter_imagem_figurinha(id: int):
    # Usa glob para encontrar o arquivo com prefixo "{id:02d}[!0-9]*" na pasta figurinhas/
    busca = os.path.join(PASTA_IMAGENS, f"{id:02d}[!0-9]*")
    arquivos = glob.glob(busca)
    
    # Retorna 404 se não encontrar
    if not arquivos:
        raise HTTPException(status_code=404, detail="Imagem não encontrada para este ID.")
    
    # Retorna FileResponse com o arquivo encontrado
    return FileResponse(arquivos[0])
