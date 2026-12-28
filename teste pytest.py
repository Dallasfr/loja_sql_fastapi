from fastapi.testclient import TestClient
from main import app

cliente = TestClient(app)

def test_produto_que_nao_existe():
    resposta = cliente.get("/produtos/99999")
    assert resposta.status_code == 404