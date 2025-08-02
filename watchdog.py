import os
import time
import subprocess
from config import TELEGRAM_BOT_TOKEN, DEEPSEEK_API_KEY

def main():
    while True:
        if os.getenv('TELEGRAM_BOT_TOKEN') and os.getenv('DEEPSEEK_API_KEY'):
            subprocess.Popen(['python', 'src/main.py'])
            break
        print('Ожидание переменных окружения...')
        time.sleep(5)

    # Мониторинг процесса в будущем можно добавить здесь

if __name__ == '__main__':
    main()
