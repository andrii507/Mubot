import asyncio
import time
import uuid

class PostScheduler:
    def __init__(self, bot):
        self.bot = bot
        self.tasks = {}  # one-off tasks
        self.periodic_tasks = {}  # periodic tasks

    async def _run_task(self, task_id, chat_id, topic, delay):
        await asyncio.sleep(delay)
        await self.bot.send_message(chat_id, f'Напоминание по теме: {topic}')
        self.tasks.pop(task_id, None)

    async def _run_periodic(self, task_id, chat_id, topic, interval):
        while task_id in self.periodic_tasks:
            await asyncio.sleep(interval)
            await self.bot.send_message(chat_id, f'Автопостинг по теме: {topic}')

    async def add_post_task(self, chat_id, topic, minutes):
        task_id = str(uuid.uuid4())
        delay = minutes * 60
        task = asyncio.create_task(self._run_task(task_id, chat_id, topic, delay))
        self.tasks[task_id] = {'topic': topic, 'in': minutes}
        return task_id

    def list_tasks(self):
        return {tid: f'{info["topic"]} через {info["in"]} мин' for tid, info in self.tasks.items()}

    def cancel_task(self, task_id):
        if task_id in self.tasks:
            self.tasks.pop(task_id, None)
            return True
        return False

    async def add_periodic_task(self, chat_id, topic, minutes):
        task_id = str(uuid.uuid4())
        interval = minutes * 60
        task = asyncio.create_task(self._run_periodic(task_id, chat_id, topic, interval))
        self.periodic_tasks[task_id] = {'topic': topic, 'every': minutes}
        return task_id

    def list_periodic(self):
        return {tid: f'{info["topic"]} каждые {info["every"]} мин' for tid, info in self.periodic_tasks.items()}

    def cancel_periodic(self, task_id):
        if task_id in self.periodic_tasks:
            self.periodic_tasks.pop(task_id, None)
            return True
        return False
