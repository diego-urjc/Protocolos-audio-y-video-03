"""
Crea una corrutina, ejecuta un gestor de eventos con ella,
 y captura y muestra su resultado. Esa corrutina (hello()),
 a su vez crea otra corrutina (other()).
"""
import asyncio


async def other():
    print('Otra ...')
    await asyncio.sleep(1)
    print('... corrutina')
    return ("Yo era other")


async def hello():
    print('¡Hola ...')
    await asyncio.sleep(1)
    print('... mundo!')
    co_other = other()
    resultado = await co_other
    print("Other me dijo: ", resultado)
    return ("Yo era hello")

def main():
    co_hello = hello()
    resultado = asyncio.run(co_hello)
    print(resultado)

if __name__ == "__main__":
    main()