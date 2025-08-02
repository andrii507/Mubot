import pytest
import asyncio
from src.scheduler import PostScheduler

@pytest.mark.asyncio
async def test_scheduler_add_cancel():
    class DummyBot:
        async def send_message(self, chat_id, text):
            pass

    bot = DummyBot()
    sched = PostScheduler(bot)
    task_id = await sched.add_post_task(123, 'test', 0)
    assert task_id in sched.tasks
    assert sched.cancel_task(task_id) is True
    assert task_id not in sched.tasks
