
from modules.database import Database


def test_database_connection():

    db = Database()

    connection = db.connect()

    assert connection.is_connected()

    connection.close()


def test_create_tables():

    db = Database()

    db.create_tables()

    connection = db.connect()
    cursor = connection.cursor()

    cursor.execute("SHOW TABLES")

    tables = [row[0] for row in cursor.fetchall()]

    assert "conversations" in tables
    assert "messages" in tables

    cursor.close()
    connection.close()
