from decimal import Decimal
from operacoes import (
    criar_cliente_com_pedidos,
    exibir_cliente_e_pedidos,
    remover_pedido_de_cliente,
    buscar_cliente
)

"""criar_cliente_com_pedidos(
    nome="Mariana Souza",
    itens=[
        ("Notebook", Decimal("4500.00")),
        ("Mouse", Decimal("150.00"))
    ],
)"""

exibir_cliente_e_pedidos("Mariana Souza")

removido = remover_pedido_de_cliente("Mariana Souza", "Mouse")
print(f"\n Mouse removido? {removido}\n")
