"""
Crea una corrutina, ejecuta un gestor de eventos con ella,
 y captura y muestra su resultado
"""
import asyncio


async def hello():
    print('¡Hola ...')
    await asyncio.sleep(1)
    print('... mundo!')
    return ("Yo era hello")

def main():
    co_hello = hello()
    resultado = asyncio.run(co_hello)
    print(resultado)

if __name__ == "__main__":
    main()
