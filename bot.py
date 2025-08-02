from aiogram import types
from aiogram.filters import Command
from config import ADMIN_USER_IDS, logger
from deepseek_client import DeepSeekClient
from context_manager import ContextManager
from scheduler import PostScheduler

class TelegramBot:
    def __init__(self, bot, dp):
        self.bot = bot
        self.dp = dp
        self.deepseek = DeepSeekClient()
        self.context = ContextManager()
        self.scheduler = PostScheduler(bot)

    async def register_handlers(self):
        # Basic commands
        self.dp.message(Command('start'))(self.cmd_start)
        self.dp.message(Command('help'))(self.cmd_help)
        self.dp.message(Command('admin'))(self.cmd_admin)
        # Post and schedule commands
        self.dp.message(Command('post'))(self.cmd_post)
        self.dp.message(Command('schedule'))(self.cmd_schedule)
        self.dp.message(Command('tasks'))(self.cmd_tasks)
        self.dp.message(Command('cancel'))(self.cmd_cancel)
        # Autoposting
        self.dp.message(Command('autopost'))(self.cmd_autopost)
        self.dp.message(Command('autopost_tasks'))(self.cmd_autopost_tasks)
        self.dp.message(Command('stop_autopost'))(self.cmd_stop_autopost)
        # Fallback
        self.dp.message(types.Message)(self.handle_message)

    async def cmd_start(self, message: types.Message):
        await message.answer('Привет! Я готов к работе. Введи /help для списка команд.')

    async def cmd_help(self, message: types.Message):
        text = (
            '/start - запуск бота\n'
            '/help - помощь\n'
            '/admin - информация об администраторах\n'
            '/post <тема> - отправить сразу\n'
            '/schedule <тема> <минуты> - запланировать одноразово\n'
            '/tasks - список одноразовых задач\n'
            '/cancel <id> - отменить одноразовую задачу\n'
            '/autopost <тема> <минуты> - запуск автопостинга\n'
            '/autopost_tasks - список автопостингов\n'
            '/stop_autopost <id> - остановить автопостинг'
        )
        await message.answer(text)

    async def cmd_admin(self, message: types.Message):
        admins = ', '.join(str(uid) for uid in ADMIN_USER_IDS)
        await message.answer(f'Список администраторов: {admins}')

    async def cmd_post(self, message: types.Message):
        args = message.get_args().split()
        if not args:
            return await message.answer('Укажи тему для поста.')
        topic = ' '.join(args)
        response = await self.deepseek.get_response(topic)
        await message.answer(f'<b>Тема:</b> {topic}\n{response}')

    async def cmd_schedule(self, message: types.Message):
        parts = message.get_args().split()
        if len(parts) < 2 or not parts[-1].isdigit():
            return await message.answer('Использование: /schedule <тема> <минуты>')
        minutes = int(parts[-1])
        topic = ' '.join(parts[:-1])
        task_id = await self.scheduler.add_post_task(message.chat.id, topic, minutes)
        await message.answer(f'Одноразовая задача {task_id} запланирована через {minutes} минут.')

    async def cmd_tasks(self, message: types.Message):
        tasks = self.scheduler.list_tasks()
        if not tasks:
            return await message.answer('Нет запланированных одноразовых задач.')
        text = '\n'.join([f'{tid}: {info}' for tid, info in tasks.items()])
        await message.answer(f'Список одноразовых задач:\n{text}')

    async def cmd_cancel(self, message: types.Message):
        task_id = message.get_args().strip()
        if not task_id:
            return await message.answer('Укажи ID задачи для отмены.')
        success = self.scheduler.cancel_task(task_id)
        msg = 'Одноразовая задача отменена.' if success else 'Задача не найдена.'
        await message.answer(msg)

    async def cmd_autopost(self, message: types.Message):
        parts = message.get_args().split()
        if len(parts) < 2 or not parts[-1].isdigit():
            return await message.answer('Использование: /autopost <тема> <минуты>')
        minutes = int(parts[-1])
        topic = ' '.join(parts[:-1])
        task_id = await self.scheduler.add_periodic_task(message.chat.id, topic, minutes)
        await message.answer(f'Автопостинг {task_id} запущен: каждые {minutes} минут.')

    async def cmd_autopost_tasks(self, message: types.Message):
        tasks = self.scheduler.list_periodic()
        if not tasks:
            return await message.answer('Нет автопостингов.')
        text = '\n'.join([f'{tid}: {info}' for tid, info in tasks.items()])
        await message.answer(f'Список автопостингов:\n{text}')

    async def cmd_stop_autopost(self, message: types.Message):
        task_id = message.get_args().strip()
        if not task_id:
            return await message.answer('Укажи ID автопостинга для остановки.')
        success = self.scheduler.cancel_periodic(task_id)
        msg = 'Автопостинг остановлен.' if success else 'Автопостинг не найден.'
        await message.answer(msg)

    async def handle_message(self, message: types.Message):
        if message.text:
            await message.answer('Я не понимаю команду. Введи /help.')
