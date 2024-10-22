import asyncio

"""
Contador simple, que avisa cuando llega un valor.
Para avisar, utiliza una variable de tipo Future. Esta variable es 
"esperable" (se puede hacer un await sobre ella), y la espera termina
cuando alguien le da un valor. Sirve, por tanto, para pasar valores
entre corrutinas. En este caso, se usan tasks (tareas), similares a
las corrutinas, pero que se lanzan en cuanto se crean, sin necesidad
de esperar por ellas.
Nótese que varias corrutinas pueden estar esperando en un futuro.
En este caso, tanto main() como avisada() lo esperan.
"""

async def contador(avisa, final, fut_aviso):
    print("Contador: comenzando...")
    for cuenta in range (1, final + 1):
        print("Contador:", cuenta)
        if cuenta == avisa:
            fut_aviso.set_result(cuenta)
        await asyncio.sleep(1)
    print("Contador: terminado")
    return (cuenta)

async def avisada(fut_aviso):
    print("Avisada: comenzando")
    aviso = await fut_aviso
    print("Avisada: recibido aviso =", aviso)
    print("Avisada: terminada")

async def main():
    print("Main: comenzando...")
    loop = asyncio.get_running_loop()
    fut_aviso = loop.create_future()
    co_counter = contador(3, 5, fut_aviso)
    task_counter = asyncio.create_task(co_counter)
    co_avisada = avisada(fut_aviso)
    asyncio.create_task(co_avisada)
    aviso = await fut_aviso
    print("Main: recibido aviso =", aviso)
    final = await task_counter
    print("Main: final =", final)

if __name__ == "__main__":
    asyncio.run(main())
