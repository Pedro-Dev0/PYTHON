import logging
import os
import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()
logger = logging.getLogger(__name__)

def _obter_config_banco(dbname: str | None = None) -> dict[str, object]:
    variaveis_obrigatorias = ["DB_NAME", "DB_USER", "DB_PASSWORD", "DB_HOST"]
    faltantes = [var for var in variaveis_obrigatorias if not os.getenv(var)]

    if faltantes and dbname is None:
        raise RuntimeError("Configuração de banco incompleta nas variaveis de ambiente")

    porta_bruta = os.getenv("DB_PORT", "5432")
    try:
        porta = int(porta_bruta)
    except ValueError as exc:
        raise RuntimeError("DB_PORT INVALIDA") from exc

    return {
        "dbname": dbname or os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "host": os.getenv("DB_HOST"),
        "port": porta,
    }

def get_connection(dbname: str | None = None) -> psycopg.Connection:
    config = _obter_config_banco(dbname = dbname)

    try:
        return psycopg.connect(
            dbname=str(config["dbname"]),
            user=str(config["user"]),
            password=str(config["password"]),
            host=str(config["host"]),
            port=int(str(config["port"])),
            row_factory=dict_row,
            connect_timeout=5,
        )
    except psycopg.Error as exc:
        logger.error("Falha ao conectar ao PostgreSQL: %s", type(exc).__name__)
        raise RuntimeError("Não foi possível conectar ao banco de dados.") from exc

def test_connection() -> None:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT VERSION()")
            row = cur.fetchone()
            if row:
                print(row["version"])

if __name__ == "__main__":
    test_connection()
    