import os
from dotenv import load_dotenv
import logging
from logging.handlers import RotatingFileHandler

# Загрузка .env
load_dotenv()

# Переменные окружения
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY')
ADMIN_USER_IDS = {int(uid) for uid in os.getenv('ADMIN_USER_IDS', '').split(',') if uid}
BOT_LANG = os.getenv('BOT_LANG', 'ru')

if not TELEGRAM_BOT_TOKEN or not DEEPSEEK_API_KEY or not ADMIN_USER_IDS:
    raise RuntimeError('Отсутствуют обязательные переменные окружения')

# Логирование
LOG_FILE = 'bot.log'
logger = logging.getLogger('telegram_bot')
logger.setLevel(logging.INFO)
file_handler = RotatingFileHandler(LOG_FILE, maxBytes=5*1024*1024, backupCount=5)
console_handler = logging.StreamHandler()
formatter = logging.Formatter('[%(asctime)s] [%(levelname)s] %(message)s')
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)
logger.addHandler(file_handler)
logger.addHandler(console_handler)
