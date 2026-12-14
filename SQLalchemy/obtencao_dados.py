from conexao_sqlalchemy import SessionLocal
from modelos import Usuario
from sqlalchemy import select

with SessionLocal() as session:
    stmt = select(Usuario.id, Usuario.nome, Usuario.email)
    resultado = session.execute(stmt)

    for linha in resultado:
        print(linha)