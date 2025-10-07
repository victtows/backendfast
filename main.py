from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Produto(BaseModel):
    id: int
    nome: str
    preco: float

produtos = [
    {"id": 1, "nome": "Notebook", "preco": 3500},
    {"id": 2, "nome": "Mouse", "preco": 300},
    {"id": 3, "nome": "Teclado", "preco": 500},
    {"id": 4, "nome": "Monitor", "preco": 800},
    {"id": 5, "nome": "Gabinete", "preco": 500},
]

ultimo_id_produto = 5

@app.get("/")
def hello():
    return {"mensagem": 'Hello World'}

@app.get("/produtos", response_model=list[Produto])
def listar_produtos():
    return produtos

@app.get("/produtos/{id}", response_model=Produto)
def obter_produto(id:int):
    for produto in produtos:
        if produto["id"] == id:
            return produto
    return {"erro": "Produto não encontrado!"}

class ProdutoCreate(BaseModel):
    nome: str
    preco: float

@app.post("/produtos/")
def criar_produto(produto: ProdutoCreate):
    global ultimo_id_produto
    novo_produto = {"id": ultimo_id_produto + 1, 'nome': Produto.nome, 'preco': Produto.preco}
    produtos.append(novo_produto)
    ultimo_id_produto += 1
    return novo_produto