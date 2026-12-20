import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


class Database:

    def __init__(self):

        self.config = {
            "host": os.getenv("DB_HOST", "localhost"),
            "user": os.getenv("DB_USER", "root"),
            "password": os.getenv("DB_PASSWORD"),
            "database": os.getenv("DB_NAME", "gemini_chatbot"),
            "use_pure": True
        }

    def connect(self):

        return mysql.connector.connect(**self.config)

    def create_tables(self):

        connection = self.connect()
        cursor = connection.cursor()

        try:

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS conversations (
                    conversation_id INT AUTO_INCREMENT PRIMARY KEY,
                    title VARCHAR(255),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    message_id INT AUTO_INCREMENT PRIMARY KEY,
                    conversation_id INT,
                    role VARCHAR(20),
                    message TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                    FOREIGN KEY (conversation_id)
                    REFERENCES conversations(conversation_id)
                    ON DELETE CASCADE
                )
            """)

            connection.commit()

        finally:
            cursor.close()
            connection.close()

    def create_conversation(self, title):

        connection = self.connect()
        cursor = connection.cursor()

        try:

            cursor.execute(
                "INSERT INTO conversations (title) VALUES (%s)",
                (title,)
            )

            conversation_id = cursor.lastrowid
            connection.commit()

            return conversation_id

        finally:
            cursor.close()
            connection.close()

    def save_message(self, conversation_id, role, message):

        connection = self.connect()
        cursor = connection.cursor()

        try:

            cursor.execute("""
                INSERT INTO messages
                (conversation_id, role, message)
                VALUES (%s, %s, %s)
            """, (conversation_id, role, message))

            connection.commit()

        finally:
            cursor.close()
            connection.close()

    def get_messages(self, conversation_id):

        connection = self.connect()
        cursor = connection.cursor(dictionary=True)

        try:

            cursor.execute("""
                SELECT role, message, created_at
                FROM messages
                WHERE conversation_id = %s
                ORDER BY message_id
            """, (conversation_id,))

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()

    def get_conversations(self):

        connection = self.connect()
        cursor = connection.cursor(dictionary=True)

        try:

            cursor.execute("""
                SELECT conversation_id, title, created_at
                FROM conversations
                ORDER BY conversation_id DESC
            """)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()