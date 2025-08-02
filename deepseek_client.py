import aiohttp
from config import DEEPSEEK_API_KEY, logger

class DeepSeekClient:
    API_URL = 'https://api.deepseek.ai/v1/chat/completions'

    async def get_response(self, topic: str) -> str:
        headers = {'Authorization': f'Bearer {DEEPSEEK_API_KEY}'}
        json = {'model': 'gpt-3.5-turbo', 'messages': [{'role':'user','content':topic}]}
        async with aiohttp.ClientSession() as session:
            try:
                async with session.post(self.API_URL, headers=headers, json=json, timeout=30) as resp:
                    data = await resp.json()
                    return data.get('choices', [{}])[0].get('message', {}).get('content', 'Нет ответа')
            except Exception as e:
                logger.error(f'DeepSeek error: {e}')
                return 'Ошибка API'
