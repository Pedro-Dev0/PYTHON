import logging
import psycopg
from conexao import get_connection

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