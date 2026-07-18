# Importa a classe FastAPI da biblioteca fastapi
from fastapi import FastAPI

# Cria a instância principal da aplicação FastAPI
app = FastAPI()

# Define o endpoint do tipo GET para o caminho raiz ("/")
@app.get("/")
def hello_world():
    # Retorna o JSON com a mensagem de boas-vindas
    return {"mensagem": "Olá, mundo! 🌍"}
