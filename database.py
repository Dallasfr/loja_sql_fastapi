import sqlite3
import os

conexão = sqlite3.connect(os.getenv("BANCO","loja.db"), check_same_thread=False)
conexão.row_factory = sqlite3.Row
conexão.execute("CREATE TABLE IF NOT EXISTS produtos(id INTEGER PRIMARY KEY, nome TEXT, preco REAL, estoque INTEGER DEFAULT 0)")
conexão.execute("CREATE TABLE IF NOT EXISTS clientes(id INTEGER PRIMARY KEY, nome TEXT, email TEXT UNIQUE, senha_hash TEXT, admin INTEGER DEFAULT 0 )")
conexão.commit()
# conexão.execute("INSERT INTO produtos(nome, preco) VALUES('camiseta', 49.90)")


def listar_produtos():
    return [dict(linha) for linha in conexão.execute("SELECT * FROM produtos").fetchall()]

def adicionar_produto(dados):
    conexão.execute("INSERT INTO produtos (nome,preco,estoque) VALUES (:nome,:preco,:estoque)", (dados)) 
    conexão.commit()

def buscar_produto(id):
    linha = conexão.execute("SELECT * FROM produtos WHERE id = ?", (id,)).fetchone()
    if linha is None:
        return None
    return dict(linha)

def apagar_produto(id):
    conexão.execute("DELETE FROM produtos WHERE ID = ?", (id,))
    conexão.commit()

def atualizar_produto(id, dados):
    dados["id"] = id
    conexão.execute("UPDATE produtos SET nome = :nome, preco = :preco, estoque = :estoque WHERE id = :id", (dados))
    conexão.commit()

def adicionar_cliente(dados):
    conexão.execute("INSERT INTO clientes (nome, email, senha_hash) VALUES (:nome, :email, :senha_hash)", (dados))
    conexão.commit()

def buscar_cliente_email(email):
    resposta = conexão.execute("SELECT * FROM clientes WHERE email =?",(email,)).fetchone()
    if resposta is None:
        return None
    return dict(resposta)