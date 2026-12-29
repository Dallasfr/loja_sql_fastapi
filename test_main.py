from fastapi.testclient import TestClient
from main import app

cliente = TestClient(app)

def test_produto_que_nao_existe():
    resposta = cliente.get("/produtos/99999")
    assert resposta.status_code == 404
def test_produto_listar():
    resposta = cliente.get("/produtos")
    assert resposta.status_code == 200
def test_delete():
    resposta = cliente.delete("/produtos/99999999")
    assert resposta.status_code == 404
def test_cliente_negativo():
    resposta = cliente.post("/produtos", json={"nome": "chinelo", "preco": -10, "estoque": 5})
    assert resposta.status_code == 422

def test_cadastrar_produto():
    resposta = cliente.post("/produtos", json={"nome": "chinelo", "preco": 30, "estoque": 5})
    assert resposta.status_code == 200
    lista = cliente.get("/produtos").json()
    assert len(lista) == 1
    assert lista[0]["nome"] == "chinelo"