from datetime import datetime

from modules.database import Database
from modules.gemini_client import GeminiClient


class Chatbot:

    def __init__(self):

        print("\nInitializing AI Chatbot...")

        self.database = Database()
        self.database.create_tables()

        self.client = GeminiClient()

        self.conversation_id = None
        self.history = []

        self.create_new_conversation()

        print("Chatbot initialized successfully!")

    def create_new_conversation(self):

        title = "Conversation " + datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        self.conversation_id = (
            self.database.create_conversation(title)
        )

        self.history = []

        print("\nNew conversation started.")
        print("Conversation ID:", self.conversation_id)

    def load_conversation(self, conversation_id):

        messages = self.database.get_messages(conversation_id)

        if not messages:
            print("\nNo messages found for this conversation.")
            return

        self.history = []

        for item in messages:

            self.history.append({
                "role": item["role"],
                "parts": [
                    {"text": item["message"]}
                ]
            })

        self.conversation_id = conversation_id

        print("\nConversation loaded successfully!")
        print("Conversation ID:", conversation_id)

        print("\nPrevious messages:")

        for item in messages:

            if item["role"] == "user":
                print("\nYou:", item["message"])
            else:
                print("\nGemini:", item["message"])

    def show_conversations(self):

        conversations = self.database.get_conversations()

        print("\n========== SAVED CONVERSATIONS ==========")

        if not conversations:
            print("No conversations available.")
            return

        for item in conversations:

            print(
                f"ID: {item['conversation_id']} | "
                f"Title: {item['title']} | "
                f"Created: {item['created_at']}"
            )

        print("=========================================")

    def send_message(self, user_message):

        # Save user message in MySQL
        self.database.save_message(
            self.conversation_id,
            "user",
            user_message
        )

        # Add user message to Gemini conversation history
        self.history.append({
            "role": "user",
            "parts": [
                {"text": user_message}
            ]
        })

        try:

            # Get response from Gemini
            bot_response = self.client.generate_response(
                self.history
            )

            # Add Gemini response to conversation history
            self.history.append({
                "role": "model",
                "parts": [
                    {"text": bot_response}
                ]
            })

            # Save Gemini response in MySQL
            self.database.save_message(
                self.conversation_id,
                "model",
                bot_response
            )

            print("\nGemini:", bot_response)

        except Exception as error:

            # Remove the failed request from in-memory history
            self.history.pop()

            print("\nError:", error)

    def run(self):

        print("\n====================================")
        print("       GEMINI AI CHATBOT")
        print("====================================")

        print("\nCommands:")
        print("/new       - Start a new conversation")
        print("/list      - Show saved conversations")
        print("/load ID   - Load a previous conversation")
        print("/exit      - Exit chatbot")

        while True:

            user_message = input("\nYou: ").strip()

            if not user_message:
                continue

            if user_message.lower() == "/exit":

                print("\nThank you for using the chatbot!")
                break

            elif user_message.lower() == "/new":

                self.create_new_conversation()

            elif user_message.lower() == "/list":

                self.show_conversations()

            elif user_message.lower().startswith("/load "):

                try:

                    conversation_id = int(
                        user_message.split(maxsplit=1)[1]
                    )

                    self.load_conversation(conversation_id)

                except (ValueError, IndexError):

                    print("Usage: /load 1")

            else:

                self.send_message(user_message)


if __name__ == "__main__":

    chatbot = Chatbot()
    chatbot.run()