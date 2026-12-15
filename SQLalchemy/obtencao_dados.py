from conexao_sqlalchemy import SessionLocal
from modelos import Usuario
from sqlalchemy import select, or_, func, desc

with SessionLocal() as session:
    stmt = select(Usuario).where(Usuario.nome.ilike("%P%"))
    resultado = session.scalars(stmt).all()

    for linha in resultado:
        print(linha)