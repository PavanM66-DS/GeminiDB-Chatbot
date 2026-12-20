
from modules.chat_history import ChatHistory


def test_add_user_message():

    history = ChatHistory()

    history.add_user_message("Hello")

    assert history.count() == 1
    assert history.get_messages()[0]["role"] == "user"


def test_add_model_message():

    history = ChatHistory()

    history.add_user_message("Hello")
    history.add_model_message("Hi there")

    assert history.count() == 2
    assert history.get_messages()[1]["role"] == "model"


def test_clear_history():

    history = ChatHistory()

    history.add_user_message("Hello")
    history.add_model_message("Hi")

    history.clear()

    assert history.count() == 0


def test_remove_last_user_message():

    history = ChatHistory()

    history.add_user_message("Hello")

    history.remove_last_user_message()

    assert history.count() == 0


def test_history_limit():

    history = ChatHistory()

    for i in range(15):

        history.add_user_message(f"Question {i}")
        history.add_model_message(f"Answer {i}")

    assert history.count() <= 20
