from typing import Optional
from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, MappedAsDataclass

class Base(MappedAsDataclass, DeclarativeBase): 
    pass

class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    nome: Mapped[str] = mapped_column(String(50))
    email: Mapped[Optional[str]] = mapped_column(String(100), unique=True)
   #telefone: Mapped[str] = mapped_column(Text)

    enderecos: Mapped[list["Endereco"]] = relationship(back_populates="usuario", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"Usuario(id={self.id!r}, nome={self.nome!r}, email={self.email!r})"

class Endereco(Base):
    __tablename__ = "enderecos"

    id: Mapped[int] = mapped_column(primary_key=True, init=False) # colodado init false para não gravar(teste)
    rua: Mapped[str] = mapped_column(String(100))
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), init=False) # aqui é a relação a nivel banco

    usuario: Mapped["Usuario"] = relationship(back_populates="enderecos", init=False) # aqui é relação a nivel de ORM ainda falta o do banco

if __name__ == "__main__":
    usuario = Usuario(nome="Carlos", email="arthur@exemplo.com")
    endereco = Endereco(rua="Rua das flores, 123")

    usuario.enderecos.append(endereco)

    print(endereco.usuario.nome)