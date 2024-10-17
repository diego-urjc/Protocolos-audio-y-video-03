import asyncio

async def hello():
    print('¡Hola ...')
    await asyncio.sleep(1)
    print('... mundo!')
    return("Yo era hello")

#async def main():
#    await asyncio.gather(hello(), hello(), hello())

resultado = asyncio.run(hello())
print(resultado)