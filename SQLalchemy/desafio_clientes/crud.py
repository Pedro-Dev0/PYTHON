from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from conexao import SessionLocal
from modelos import Cliente, Pedido
from decimal import Decimal

def criar_cliente(nome: str, email: str | None = None) -> Cliente:
    with SessionLocal() as session:
        cliente = Cliente(nome=nome, email=email)
        session.add(cliente)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ValueError("Já existe o mesmo cadastrado com o e-mail '{email}'")
        session.refresh(cliente)
        return cliente

def listar_clientes() -> list[Cliente]:
    with SessionLocal() as session:
        stmt = select(Cliente).order_by(Cliente.id)
        return list(session.scalars(stmt).all())

def criar_pedido(cliente_id: int, item: str, valor: Decimal | float | str) -> Pedido:
    valor_decimal = valor if isinstance(valor, Decimal) else Decimal(str(valor))

    with SessionLocal() as session:
        cliente = session.get(Cliente, cliente_id)
        if cliente is None:
            raise ValueError(f"Cliente com id {cliente_id} não encontrado")

        pedido = Pedido(item=item, valor=valor_decimal, cliente_id=cliente_id)
        session.add(pedido)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ValueError("Não foi possível salvar o pedido devido a restrição no banco.")
        session.refresh(pedido)
        return pedido