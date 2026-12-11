import logging
import os
import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()
logger = logging.getLogger(__name__)

#CONEXÃO COM BANCO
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


#PARTE FEITA PARA INSERÇÃO DE DADOS
def criar_tabela_cursos() -> None:
    query = """
        CREATE TABLE IF NOT EXISTS cursos (
            id SERIAL PRIMARY KEY,
            titulo TEXT NOT NULL,
            instrutor TEXT NOT NULL,
            duracao_horas INT NOT NULL CHECK (duracao_horas > 0),
            nivel TEXT NOT NULL CHECK (nivel IN ('INICIANTE', 'INTERMEDIARIO', 'AVANCADO'))
        );
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)

def cadastrar_curso(titulo: str, instrutor: str, duracao_horas: int, nivel: str) -> int:
    if duracao_horas <= 0:
        raise ValueError("Horas negativas ou zeradas insira novamente!")
    elif nivel not in ('INICIANTE', 'INTERMEDIARIO', 'AVANCADO'):
        raise ValueError("Colocado um nivel incoerente")
    elif not titulo.strip() or not instrutor.strip():
        raise ValueError("Está faltando titulo ou instrutor arrume!")
    query = """
        INSERT INTO cursos (titulo, instrutor, duracao_horas, nivel)
        VALUES (
            %s, %s, %s, %s
        ) RETURNING ID;
    """
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (titulo, instrutor, duracao_horas, nivel))
                linha = cur.fetchone()
                if not linha:
                    raise RuntimeError("Falha ao obter o ID do curso cadastrado.")
                else:
                    return int(linha["id"])
    except psycopg.Error as exc:
        logging.exception("Falha ao executar INSERT na tabela cursos.")
        raise RuntimeError("Erro ao cadastrar curso no banco de dados") from exc

#criar_tabela_cursos() já criado o banco


#PARTE DE MANIPULAÇÃO DESSES DADOS
def listar_cursos() -> list[dict]:
    query = """
        SELECT id, titulo, instrutor, duracao_horas, nivel FROM cursos;
    """

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                linhas = cur.fetchall()
                return linhas
    except psycopg.Error as exc:
        logging.exception("Falha ao executar SELECT na tabela cursos.")
        raise RuntimeError("Erro ao listar os cursos no banco de dados") from exc

def listar_cursos_por_nivel(nivel: str) -> list[dict]:
    if nivel not in ("INICIANTE", "INTERMEDIARIO", "AVANCADO"):
        raise ValueError("Valor inserido errado peço que coloque INICIANTE, INTERMEDIARIO ou AVANCADO.")
    
    query = """
    SELECT id, titulo, instrutor, duracao_horas, nivel FROM cursos WHERE nivel = %s 
    ORDER BY titulo ASC;
    """

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (nivel,))
                niveis = cur.fetchall()
                return niveis
    except psycopg.Error as exc:
        logging.exception("Falha ao listar cursos por nível: %s", nivel)
        raise RuntimeError ("Erro ao listar cursos por nível no banco de dados.") from exc

def buscar_curso_por_id(curso_id: int) -> dict | None:
    query = """
        SELECT id, titulo, instrutor, duracao_horas, nivel FROM cursos
        WHERE id = %s;
    """
    try: 
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (curso_id,))
                linha = cur.fetchone()
                return linha
    except psycopg.Error as exc:
        logging.exception("Falha ao executar o SELECT na busca do id.")
        raise RuntimeError("Erro ao procurar o curso no banco de dados por ID.") from exc

def atualizar_curso(
        curso_id: int,
        titulo: str | None = None,
        instrutor: str | None = None,
        duracao_horas: int | None = None,
        nivel: str | None = None,
) -> bool:
    campos: list[str] = []
    valores: list[object] = []

    if titulo is not None:
        campos.append("titulo = %s")
        valores.append(titulo)

    if instrutor is not None:
        campos.append("instrutor = %s")
        valores.append(instrutor)

    if duracao_horas is not None:
        campos.append("duracao_horas = %s")
        valores.append(duracao_horas)

    if nivel is not None:
        campos.append("nivel = %s")
        valores.append(nivel)

    if not campos:
        return False

    query = f"""
        UPDATE cursos
        SET {", ".join(campos)}
        WHERE id = %s;
    """

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (*valores, curso_id))
                return cur.rowcount > 0
    except psycopg.Error as exc:
            logging.exception("Falha ao atualizar curso com id=%s.", curso_id)
            raise RuntimeError("Erro ao atualizar o curso no banco de dados.") from exc

def atualizar_duracao(curso_id: int, novas_horas: int) -> bool:
    if novas_horas <= 0:
        raise ValueError("Horas negativas ou zeradas insira novamente!")
    
    query = """
        UPDATE cursos SET duracao_horas = %s
        WHERE id = %s;
    """
    
    try:   
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (novas_horas, curso_id, ))
                return cur.rowcount > 0
    except psycopg.Error as exc:
        logging.exception("Falha ao atualizar duração do curso id=%s.", curso_id)
        raise RuntimeError("Erro ao atualizar duração do curso no banco de dados.") from exc
    
def excluir_curso(curso_id: int) -> bool:
    query = """
        DELETE FROM cursos
        WHERE id = %s;
    """
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (curso_id, ))
                return cur.rowcount > 0
    except psycopg.Error as exc:
        logging.exception("Falha ao deletar curso com id=%s.", curso_id)
        raise RuntimeError("Erro ao deletar o curso no banco de dados.") from exc        
