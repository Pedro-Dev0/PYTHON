from buscar_dados import (
    atualizar_curso,
    buscar_curso_por_id,
    excluir_curso,
    listar_cursos,
)
from inserir_dados import (
    cadastrar_curso,
    criar_tabela_cursos,
)

def testar() -> None:
    criar_tabela_cursos()
    print("tabela verificada com sucesso!")

    listar_cursos()
    print(listar_cursos())

    buscar_curso_por_id(999999)
    print(buscar_curso_por_id(999999))

if __name__ == "__main__":
    testar()