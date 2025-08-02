import asyncio
from aiogram import Bot, Dispatcher
from config import TELEGRAM_BOT_TOKEN, logger
from bot import TelegramBot

async def main():
    bot = Bot(token=TELEGRAM_BOT_TOKEN, parse_mode='HTML')
    dp = Dispatcher()

    # Сброс накопившихся апдейтов
    await bot.delete_webhook(drop_pending_updates=True)

    tg = TelegramBot(bot, dp)
    await tg.register_handlers()
    logger.info('Запуск polling...')
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except Exception as e:
        logger.exception('Fatal error:')
