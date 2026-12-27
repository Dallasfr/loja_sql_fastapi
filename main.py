from fastapi import FastAPI, HTTPException
from database import listar_produtos, adicionar_produto, buscar_produto, apagar_produto, atualizar_produto
from pydantic import BaseModel, Field

app = FastAPI()

class Produto(BaseModel):
    nome: str = Field(min_length= 2)
    preco: float = Field(gt=0)
    estoque: int = Field(ge=0)
class Patch(BaseModel):
    nome : str | None = Field(None, min_length= 2)
    preco : float  | None = Field(None, gt=0)
    estoque : int | None = Field(None, ge=0)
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
    if produto.nome is None:
        produto.nome = confirm["nome"]
    if produto.preco is None:
        produto.preco = confirm["preco"]
    if produto.estoque is None:
        produto.estoque = confirm["estoque"]
    atualizar_produto(id, produto.model_dump())
    return {"mensagem" : "produto atualizado"} 
