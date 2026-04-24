class MemoryTaskRepository:
    def __init__(self):
        self._storage = []
        self._current_id = 1

    async def add(self, task):
        task.id = self._current_id
        self._storage.append(task)
        self._current_id += 1
        return task