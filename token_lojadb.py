import os
from datetime import datetime, timedelta, timezone
import jwt

CHAVE = os.getenv("CHAVE", "chave-aleatoria-criada-para-teste")

def criar_token(id):
    validade = datetime.now(timezone.utc) + timedelta(hours=1)
    return jwt.encode({"sub": str(id), "exp": validade}, CHAVE, algorithm="HS256") 