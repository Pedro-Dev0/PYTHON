import time
import asyncio

async def preparar_prato_assincrono(nome_prato: str, tempo: int):
    print(f"Começou o preparo: {nome_prato}")
    await asyncio.sleep(tempo)
    print(f"Prato pronto: {nome_prato}")

async def principal_assincrono():
    tempo_inicial = time.time()

    await asyncio.gather(
        preparar_prato_assincrono("Lasanha", 3),
        preparar_prato_assincrono("Salada", 1)
    )

    tempo_total = time.time() - tempo_inicial
    print(f"Tempo total gasto: {tempo_total:.2f} segundos")

if __name__ == "__main__":
    asyncio.run(principal_assincrono())