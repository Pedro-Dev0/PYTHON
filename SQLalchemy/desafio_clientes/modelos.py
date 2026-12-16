from sqlalchemy.orm import DeclarativeBase, MappedAsDataclass, Mapped, mapped_column, relationship
from sqlalchemy import String, Numeric, ForeignKey
from decimal import Decimal
from typing import Optional

class Base(DeclarativeBase, MappedAsDataclass):
    pass

class Cliente(Base):
    __tablename__ = "clientes"
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    nome: Mapped[str] = mapped_column(String(50))
    email: Mapped[Optional[str]] = mapped_column(String(100), unique=True)

    pedidos: Mapped[list["Pedido"]] = relationship(back_populates="cliente", cascade="all, delete-orphan", init=False)

class Pedido(Base):
    __tablename__ = "pedidos"
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    item: Mapped[str] = mapped_column(String(100))
    valor: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.id"), init=False)

    cliente: Mapped["Cliente"] = relationship(back_populates="pedidos", init=False)