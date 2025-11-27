import asyncio


class worker:
    def __init__(self, name):
        self.name = name

    async def process(self, task):
        print(f"Worker {self.name} is processing data: {task}...")
        await asyncio.sleep(1)  # Simulate a time-consuming task

        # iniciamos una tarea lenta para ver la concurrencia
        await asyncio.sleep(1)

        return f"Worker {self.name} procesado: {task}"