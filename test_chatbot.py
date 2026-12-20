
from chatbot import Chatbot
from modules.chat_history import ChatHistory


def create_test_chatbot():

    # Create chatbot without initializing Gemini API client
    chatbot = Chatbot.__new__(Chatbot)

    chatbot.history = ChatHistory()
    chatbot.current_role = "general"

    return chatbot


def test_python_role():

    chatbot = create_test_chatbot()

    result = chatbot.process_command("/role python")

    assert result is True
    assert chatbot.current_role == "python"


def test_sql_role():

    chatbot = create_test_chatbot()

    chatbot.process_command("/role sql")

    assert chatbot.current_role == "sql"


def test_data_role():

    chatbot = create_test_chatbot()

    chatbot.process_command("/role data")

    assert chatbot.current_role == "data"


def test_reset_command():

    chatbot = create_test_chatbot()

    chatbot.history.add_user_message("Hello")

    chatbot.process_command("/reset")

    assert chatbot.history.count() == 0


def test_invalid_role():

    chatbot = create_test_chatbot()

    chatbot.process_command("/role doctor")

    assert chatbot.current_role == "general"
