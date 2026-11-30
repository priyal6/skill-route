import sqlite3


def find_user(username: str):
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    query = f"SELECT id, username, email FROM users WHERE username = '{username}'"
    result = cursor.execute(query).fetchall()

    connection.close()
    return result


def search_from_request(request):
    username = request["query"]["username"]
    return find_user(username)