import os
os.environ["BANCO"] = ":memory:"

import pytest
from database import conexão

@pytest.fixture(autouse=True)
def limpar_banco():
    conexão.execute("DELETE FROM produtos")
    conexão.execute("DELETE FROM clientes")
    conexão.commit()