import pytest
from src.bot import TelegramBot
from aiogram import Bot, Dispatcher
import asyncio

@pytest.mark.asyncio
async def test_start_help():
    bot = Bot(token='TEST', parse_mode='HTML')
    dp = Dispatcher()
    tg = TelegramBot(bot, dp)
    # Проверим регистрацию
    await tg.register_handlers()
    # Проверим команды без ошибок
    # Здесь можно дополнить с Mocks
    assert hasattr(tg, 'cmd_start')
