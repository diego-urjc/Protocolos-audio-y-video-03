import asyncio

async def hello(id):
    print('¡Hola ...')
    await asyncio.sleep(1)
    print('... mundo!')
    return(f"Yo era hello {id}")

async def main():
    co_h1 = hello(1)
    co_h2 = hello(2)
    co_h3 = hello(3)
    result = await asyncio.gather(co_h1, co_h2, co_h3)
    print(result)

asyncio.run(main())
