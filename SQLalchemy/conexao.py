import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from modelos import *

load_dotenv()

def obter_engine():
    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD" , "Admin@123")
    db_host = os.getenv("DB_HOST", "localhost")
    db_port = int(os.getenv("DB_PORT", "5432"))
    db_name = os.getenv("DB_NAME")

    #DATABASE_URL = f"postgresql+psycopg://usuario:senha@host:porta/nome_banco"
    DATABASE_URL = URL.create(
        "postgresql+psycopg",
        username=db_user,
        password=db_password,
        host=db_host,
        port=db_port,
        database=db_name,
    )

    engine = create_engine(DATABASE_URL, echo=True)
    return engine

engine = obter_engine()

Base.metadata.create_all(engine)

if __name__ == "__main__":
    with engine.connect() as conn:
        query = text("SELECT 'Olá do SQLAlchemy 2.0 Moderno!' AS mensagem")

        resultado = conn.execute(query)
        mensagem = resultado.scalar()

        print("\n" + "="*55)
        print(f"Sucesso na Integração! Retorno do banco {mensagem}")
        print("\n" + "="*55)