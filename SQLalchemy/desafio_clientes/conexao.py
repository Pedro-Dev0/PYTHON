import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, MetaData, Table
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

load_dotenv()

db_name = os.getenv("DB_NAME")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")

DATABASE_URL = f"postgresql+psycopg://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

async_engine = create_async_engine(DATABASE_URL)
AsyncSessionLocal = async_sessionmaker(async_engine,
expire_on_commit=False,
autoflush=False,
autocommit=False,
)

if __name__ == "__main__":

    with engine.connect() as conn:
        resultado = conn.execute(text("SELECT 1")).scalar()
        print("Conexão OK! Retorno:", resultado)


metadata = MetaData()

tabela_clientes = Table("clientes", metadata, autoload_with=async_engine)

def carregar_tabela(conn):
    return Table("clientes", metadata, autoload_with=conn)

async def foo():
    async with async_engine.connect() as conn:
        conn.run_sync()
