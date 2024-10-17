import asyncio

counter = 1
async def hello():
    global counter
    my_counter = counter
    counter += 1
    print('¡Hola ...')
    await asyncio.sleep(1)
    print('... mundo!')
    return(f"Yo era hello {my_counter}")

async def main():
    result = await asyncio.gather(hello(), hello(), hello())
    print(result)

asyncio.run(main())
