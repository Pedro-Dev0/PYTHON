import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker
from modelos import *

load_dotenv()

db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD" , "Admin123")
db_host = os.getenv("DB_HOST", "localhost")
db_port = int(os.getenv("DB_PORT", "5432"))
db_name = os.getenv("DB_NAME")
DATABASE_URL = URL.create(
        "postgresql+psycopg",
        username=db_user,
        password=db_password,
        host=db_host,
        port=db_port,
        database=db_name,
    )

def obter_engine():
    #DATABASE_URL = f"postgresql+psycopg://usuario:senha@host:porta/nome_banco"
    
    engine = create_engine(DATABASE_URL, echo=True)
    return engine

engine = obter_engine()

SessionLocal = sessionmaker(bind=engine)

if __name__ == "__main__":
    try:
        with SessionLocal() as session:
            novo_usuario = Usuario(nome="Pedro Sampaio", email="{novo_usuario.nome}@exemplo.com")
            session.add(novo_usuario)
            session.commit()
    except Exception as e:
        print(f"Erro capturado! A transação sofreu rollback automático. Detalhe: {e}")

    with engine.connect() as conn:
        query = text("SELECT 'Olá do SQLAlchemy 2.0 Moderno!' AS mensagem")

        resultado = conn.execute(query)
        mensagem = resultado.scalar()

        print("\n" + "="*55)
        print(f"Sucesso na Integração! Retorno do banco {mensagem}")
        print("\n" + "="*55)