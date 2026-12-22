import pymysql


class Database:
    def __init__(self):
        # подключение к MySQL
        self.connection = pymysql.connect(
            host="localhost",
            user="root",
            password="root",
            database="flask_auth",
            cursorclass=pymysql.cursors.DictCursor,
        )
        self.cursor = self.connection.cursor()

    def get_user(self, username):
        # ищем пользователя по имени, если нет - вернётся None
        self.cursor.execute(
            "SELECT * FROM users WHERE user_name = %s", (username,)
        )
        return self.cursor.fetchone()

    def create_user(self, username, password):
        # добавляем пользователя; если имя занято - IntegrityError (UNIQUE)
        self.cursor.execute(
            "INSERT INTO users (user_name, user_password) VALUES (%s, %s)",
            (username, password),
        )
        self.connection.commit()
        return self.cursor.lastrowid

    def close(self):
        self.cursor.close()
        self.connection.close()
