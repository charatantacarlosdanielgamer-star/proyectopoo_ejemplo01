import asyncio

from worker import worker

async def main():
    w1 = worker("worker1")
    w2 = worker("worker2")

    tarea1 = w1.process("tarea A")
    tarea2 = w2.process("tarea B")
    
    #asyncio.gather para correr las tareas concurrentemente
    resultados = await asyncio.gather(tarea1, tarea2)
    
    print(resultados)

asyncio.run(main())