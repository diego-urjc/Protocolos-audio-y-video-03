import asyncio

async def hello():
    print('¡Hola ...')
    await asyncio.sleep(1)
    print('... mundo!')

co_h1 = hello()
co_h2 = hello()
co_h3 = hello()

asyncio.run(co_h1)
asyncio.run(co_h2)
asyncio.run(co_h3)
