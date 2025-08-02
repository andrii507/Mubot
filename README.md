# Telegram Bot for Replit

Готовый проект Telegram-бота для запуска на Replit.

## Настройка

1. Переименуй `.env.example` в `.env` и заполни переменные:
   ```
   TELEGRAM_BOT_TOKEN=...
   ADMIN_USER_IDS=...
   DEEPSEEK_API_KEY=...
   BOT_LANG=ru
   ```

2. В Replit:
   - Добавь необходимые переменные окружения через Secrets.
   - Установи зависимости: `pip install -r requirements.txt`.

3. Запуск:
   ```
   python src/main.py
   ```
