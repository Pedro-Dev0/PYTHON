from sqlalchemy.orm import sessionmaker
from conexao_sqlalchemy import engine
from modelos import Usuario

SessionLocal = sessionmaker(bind=engine)

try:
    with SessionLocal() as session:
        novo_usuario = Usuario(nome="Juliana Costa", email="julianaCosta@exemplo.com")
        session.add(novo_usuario)
        session.commit
except Exception as e:
    print(f"Erro capturado! A transação sofreu rollback automático. Detalhe: {e}")