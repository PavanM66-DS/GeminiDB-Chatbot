
from modules.config import MAX_HISTORY_MESSAGES


class ChatHistory:

    def __init__(self):
        self.messages = []

    def add_user_message(self, message):

        self.messages.append({
            "role": "user",
            "parts": [{"text": message}]
        })

        self.trim_history()

    def add_model_message(self, message):

        self.messages.append({
            "role": "model",
            "parts": [{"text": message}]
        })

        self.trim_history()

    def trim_history(self):

        while len(self.messages) > MAX_HISTORY_MESSAGES:

            self.messages.pop(0)

            if self.messages and self.messages[0]["role"] == "model":
                self.messages.pop(0)

    def remove_last_user_message(self):

        if self.messages and self.messages[-1]["role"] == "user":
            self.messages.pop()

    def clear(self):

        self.messages.clear()

    def get_messages(self):

        return self.messages

    def count(self):

        return len(self.messages)
