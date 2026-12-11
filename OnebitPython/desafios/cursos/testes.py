from cursos import (
    atualizar_curso,
    buscar_curso_por_id,
    excluir_curso,
    listar_cursos,
    cadastrar_curso,
    criar_tabela_cursos,
    listar_cursos_por_nivel,
    atualizar_duracao,
)

def testar() -> None:
    criar_tabela_cursos()
    print("tabela verificada com sucesso!")

    #print(listar_cursos())
    #print(listar_cursos_por_nivel("INTERMEDIARIO"))

    #print(buscar_curso_por_id(1))

    #print(atualizar_curso(2, titulo="Python Avançado",instrutor="Marcelo",duracao_horas=35, nivel="AVANCADO"))

    #print(excluir_curso(2))
    """
    try:
        print(cadastrar_curso(
            "React e PostgreSQL", "Pedro", 20, "INTERMEDIARIO"
            ))
    except ValueError as erro:
        print(erro)    """

    #print(atualizar_duracao(999999, 20))

    iniciante = listar_cursos_por_nivel("INICIANTE")
    for curso in iniciante:
        print(f"{curso['id']} | {curso['titulo']} | Instrutor(a): {curso['instrutor']} | Duração:{curso['duracao_horas']}h")

    
if __name__ == "__main__":
    testar()


