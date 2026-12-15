from conexao_sqlalchemy import SessionLocal
from modelos import Usuario, Endereco
from sqlalchemy import select

"""with SessionLocal() as session:
    novo_usuario = Usuario(
        nome="Ana Silva",
        email="ana@exemplo.com",
        enderecos=[Endereco(rua="Av. Paulista, 1000")]
    )

    session.add(novo_usuario)

    session.commit()"""

"""with SessionLocal() as session:
    stmt = select(Usuario).where(Usuario.email == "ana@exemplo.com")
    usuario = session.scalars(stmt).first()

    if not usuario:
        exit()
    else:
        print(usuario)

    usuario.nome = "Ana S. Santos"
    session.commit()"""

with SessionLocal() as session:
    stmt = select(Usuario).where(Usuario.email == "ana@exemplo.com")
    usuario = session.scalars(stmt).first()

    if not usuario:
        exit()
    else:
        print(usuario)

    session.delete(usuario)
    session.commit()