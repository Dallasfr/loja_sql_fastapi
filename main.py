from fastapi import FastAPI, HTTPException
from database import listar_produtos, adicionar_produto, buscar_produto, apagar_produto, atualizar_produto, adicionar_cliente, buscar_cliente_email
from pydantic import BaseModel, Field, EmailStr
from pwdlib import PasswordHash
from token_lojadb import criar_token

app = FastAPI()
cofre = PasswordHash.recommended()

class Produto(BaseModel):
    nome: str = Field(min_length= 2)
    preco: float = Field(gt=0)
    estoque: int = Field(ge=0)
class Patch(BaseModel):
    nome : str | None = Field(None, min_length= 2)
    preco : float  | None = Field(None, gt=0)
    estoque : int | None = Field(None, ge=0)
class Cliente(BaseModel):
    nome: str = Field(min_length=2)
    email: EmailStr
    senha: str = Field(min_length=8)
class Login(BaseModel):
    email: EmailStr
    senha: str

@app.get("/produtos")
def pegar_produtos():
    return listar_produtos()

@app.post("/produtos")
def criar_produto(produto: Produto):   
    adicionar_produto(produto.model_dump())
    return {"mensagem":"produto adicionado"}

@app.get("/produtos/{id}")
def pegar_produto(id:int):
    produto = buscar_produto(id)
    if produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produto

@app.delete("/produtos/{id}")
def deletar_produto(id: int):
    produto = buscar_produto(id)
    if produto is None:
        raise HTTPException(status_code=404, detail="produto não encontrado")
    apagar_produto(id)
    return {"mensagem" : "produto deletado"}

@app.put("/produtos/{id}")
def modificar_produto(id:int, produto:Produto):
    id_certo = buscar_produto(id)
    if id_certo is None:
        raise HTTPException(status_code=404, detail="produto não encontrado")
    atualizar_produto(id, produto.model_dump())
    return {"mensagem" : "produto atualizado"}

@app.patch("/produtos/{id}")
def patch_produto(id: int, produto : Patch):
    confirm = buscar_produto(id)
    product = produto.model_dump(exclude_unset=True)
    if confirm is None:
        raise HTTPException(status_code=404, detail="produto não encontrado")
    confirm.update(product)
    atualizar_produto(id, confirm)
    return {"mensagem" : "produto atualizado"} 

@app.post("/clientes")
def criar_cliente(cliente: Cliente):
    if buscar_cliente_email(cliente.email) is not None:
        raise HTTPException(status_code=409, detail="email já existente")
    dados = cliente.model_dump()
    senha = dados.pop("senha")
    dados["senha_hash"] = cofre.hash(senha)
    adicionar_cliente(dados)
    return {"mensagem" : "cliente cadastrado com sucesso"}

@app.post("/login")
def fazer_login(login: Login):
    busca = buscar_cliente_email(login.email)
    if busca is None:
        raise HTTPException(status_code=401, detail="email ou senha incorretos")
    senha = login.senha
    if cofre.verify(senha, busca["senha_hash"]) is False:
        raise HTTPException(status_code=401, detail="email ou senha incorretos")
    return {"token": criar_token(busca["id"])}