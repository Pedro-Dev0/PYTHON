import asyncio
import sys
from conexao import AsyncSessionLocal
from sqlalchemy import select
from modelos import Cliente

async def obter_clientes() -> None:
    async with AsyncSessionLocal() as session:
        stmt = select(Cliente)
        resultado = await session.scalars(stmt)
        clientes = resultado.all()

        for cliente in clientes:
            print(cliente.nome)

if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(obter_clientes())