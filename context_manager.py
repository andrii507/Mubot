class ContextManager:
    def __init__(self, max_len=15):
        self.store = {}
        self.max_len = max_len

    def add(self, chat_id, role, content):
        conv = self.store.setdefault(chat_id, [])
        conv.append({'role': role, 'content': content})
        if len(conv) > self.max_len:
            conv.pop(0)

    def get(self, chat_id):
        return self.store.get(chat_id, [])
