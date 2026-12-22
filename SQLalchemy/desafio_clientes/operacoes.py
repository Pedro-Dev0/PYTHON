from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.exc import IntegrityError
from conexao import SessionLocal
from modelos import Cliente, Pedido
from decimal import Decimal

def criar_cliente(nome: str, email: str | None = None) -> Cliente:
    email_limpo = email.strip() if email and email.strip() else None
    with SessionLocal() as session:
        cliente = Cliente(nome=nome, email=email_limpo)
        session.add(cliente)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ValueError(f"Não foi possível registrar o cliente com o email: {email_limpo}")
        session.refresh(cliente)
        return cliente

def listar_clientes() -> list[Cliente]:
    with SessionLocal() as session:
        stmt = select(Cliente).options(selectinload(Cliente.pedidos)).order_by(Cliente.id)
        return list(session.scalars(stmt).all())

def buscar_cliente_por_id(cliente_id: int) -> Cliente | None:
    with SessionLocal() as session:
        cliente = select(Cliente).options(selectinload(Cliente.pedidos)).where(Cliente.id == cliente_id)
        return cliente

def buscar_cliente_por_nome(nome: str) -> Cliente | None:
    with SessionLocal() as session:
        stmt = select(Cliente).options(selectinload(Cliente.pedidos)).where(Cliente.nome.ilike(nome))
        return session.scalars(stmt).first()

def criar_cliente_com_pedidos(nome: str, itens: list[tuple[str, Decimal]], email: str | None = None) -> Cliente:
    email_limpo = email.strip() if email and email.strip() else None
    with SessionLocal() as session:
        cliente = Cliente(nome=nome, email=email_limpo)
        for nome_item, valor_item in itens:
            pedido = Pedido(item=nome_item, valor=valor_item)
            cliente.pedidos.append(pedido)
        session.add(cliente)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ValueError(f"Não foi possível registrar o cliente com o email: {email_limpo}")
        stmt = (
            select(Cliente).options(selectinload(Cliente.pedidos)).where(Cliente.id == cliente.id)
        )
        return session.scalars(stmt).one()

def exibir_cliente_e_pedidos(nome: str) -> None:
    with SessionLocal() as session:
        stmt = select(Cliente).options(selectinload(Cliente.pedidos)).where(Cliente.nome.ilike(nome))
        cliente = session.scalars(stmt).first()
        if cliente is None:
            print(f"Cliente de nome: {nome} não encontrado!")
            return
        print(f"Cliente: {cliente.nome}")
        for pedido in cliente.pedidos:
            print(f" -{pedido.item}: R$ {pedido.valor}")

def remover_pedido_de_cliente(nome_cliente: str, nome_item: str) -> bool:
    with SessionLocal() as session:
        stmt = select(Cliente).options(selectinload(Cliente.pedidos)).where(Cliente.nome.ilike(nome_cliente))
        cliente = session.scalars(stmt).first()
        if cliente is None:
            return False

        pedido_alvo = None
        for pedido in cliente.pedidos:
            if pedido.item.lower() == nome_item.strip().lower():
                pedido_alvo = pedido
                break

        if pedido_alvo is None:
            return False

        cliente.pedidos.remove(pedido_alvo)
        session.commit()
        return True


