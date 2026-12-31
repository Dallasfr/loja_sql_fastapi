from fastapi.testclient import TestClient
from main import app
from database import buscar_cliente_email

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

def test_patch_produto():
    cliente.post("/produtos", json={"nome": "chinelo", "preco": 30, "estoque": 5})
    resposta = cliente.patch("/produtos/1", json={"nome": "casaco", "preco": 200})
    assert resposta.status_code == 200
    confirm = cliente.get("/produtos/1").json()
    assert confirm["nome"] == "casaco"
    assert confirm["preco"] == 200
    assert confirm["estoque"] == 5

def test__put_produto():
    cliente.post("/produtos", json={"nome": "chinelo", "preco": 30, "estoque": 5})
    resposta = cliente.put("/produtos/1", json={"nome": "casaco", "preco": 200, "estoque": 10})
    assert resposta.status_code == 200
    confirm = cliente.get("/produtos/1").json()
    assert confirm["nome"] == "casaco"
    assert confirm["preco"] == 200
    assert confirm["estoque"] == 10

def test_delete_produto():
    cliente.post("/produtos", json={"nome": "chinelo", "preco": 30, "estoque": 5})
    resposta = cliente.delete("/produtos/1")
    assert resposta.status_code == 200
    confirm = cliente.get("/produtos/1")
    assert confirm.status_code == 404

def test_cadastro_cliente():
    resposta = cliente.post("/clientes", json={"nome": "Guilherme", "email": "guilherme@gmail.com", "senha": "guilherme123"})
    assert resposta.status_code == 200

def test_clientes_email_repetido():
    cliente.post("/clientes", json={"nome": "Guilherme", "email": "guilherme@gmail.com", "senha": "guilherme123"})
    resposta = cliente.post("/clientes", json={"nome": "Gael", "email": "guilherme@gmail.com", "senha": "gael12345"})
    assert resposta.status_code == 409

def test_clientes_erro():
    assert cliente.post("/clientes", json={"nome": "Guilherme", "email": "guilherme.com", "senha": "guilherme123"}).status_code == 422
    assert cliente.post("/clientes", json={"nome": "G", "email": "guilherme@gmail.com", "senha": "guilherme123"}).status_code == 422
    assert cliente.post("/clientes", json={"nome": "Guilherme", "email": "guilherme@gmail.com", "senha": "123"}).status_code == 422

def test_senha_hash():
    cliente.post("/clientes", json={"nome": "Guilherme", "email": "guilherme@gmail.com", "senha": "guilherme123"})
    resposta = buscar_cliente_email("guilherme@gmail.com")
    assert resposta["senha_hash"] != "guilherme123"

def test_login():
    cliente.post("/clientes", json={"nome": "Guilherme", "email": "guilherme@gmail.com", "senha": "guilherme123"})
    resposta = cliente.post("/login", json={"email": "guilherme@gmail.com", "senha": "guilherme123"})
    assert resposta.status_code == 200
    assert "token" in resposta.json()

def test_login_errado():
    cliente.post("/clientes", json={"nome": "Guilherme", "email": "guilherme@gmail.com", "senha": "guilherme123"})
    resposta = cliente.post("/login", json={"email": "guilherme@gmail.com", "senha": "sla12345233"})
    assert resposta.status_code == 401

def test_login_nao_cadastrado():
    resposta = cliente.post("/login", json={"email": "guilherme@gmail.com", "senha": "sla12345233"})
    assert resposta.status_code == 401