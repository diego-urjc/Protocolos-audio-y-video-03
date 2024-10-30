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

async def contador(id, avisa, final, fut_aviso):
    print(f"Contador {id} : comenzando...")
    for cuenta in range (1, final + 1):
        print(f"Contador {id}:", cuenta)
        if cuenta == avisa:
            fut_aviso.set_result(cuenta)
        await asyncio.sleep(1)

    print(f"Contador {id}: terminado")

    return (cuenta)

async def avisada(id,fut_aviso):
    print(f"Avisada {id}: comenzando")
    aviso = await fut_aviso
    print(f"Avisada {id}: recibido aviso =", aviso)
    print(f"Avisada {id}: terminada")

async def main():
    print("Main: comenzando...")
    loop = asyncio.get_running_loop()
    fut_aviso = loop.create_future()
    fut_aviso2 = loop.create_future()
    co_counter = contador('A',3, 5, fut_aviso)
    task_counter = asyncio.create_task(co_counter)
    co_counter2 = contador('B',3, 5, fut_aviso2)
    task_counter2 = asyncio.create_task(co_counter2)
    co_avisada = avisada('A',fut_aviso)
    asyncio.create_task(co_avisada)
    co_avisada2 = avisada('B',fut_aviso2)
    asyncio.create_task(co_avisada2)
    aviso = await fut_aviso
    aviso2 = await fut_aviso2
    print("Main: recibido aviso =", aviso)
    print("Main: recibido aviso =", aviso2)
    final = await task_counter
    final2 = await task_counter2
    print("Main: final =", final)
    print("Main: final =", final2)

if __name__ == "__main__":
    asyncio.run(main())
