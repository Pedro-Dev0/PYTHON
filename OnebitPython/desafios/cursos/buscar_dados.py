import logging
import psycopg
from conexao import get_connection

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
