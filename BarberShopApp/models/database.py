import os
import psycopg2
from Config import Config 
from flask_bcrypt import Bcrypt
from models.data_classes import User

bcrypt = Bcrypt()
class Database:
    def register_user(self,name, phone, email, description, password):
            """ Registers a new user """
            hashed_password = bcrypt.generate_password_hash(password, rounds=12).decode('utf-8')
            qry = "INSERT INTO users (name, phone, email, description, password) VALUES (%s, %s, %s, %s, %s, %s)"
            with self.__connection.cursor() as curr:
                try:
                    curr.execute(qry, (name, phone, email, description, hashed_password))
                    return True
                except Exception as e:
                    print(e)
                    return False

    def get_user(self, email):
        username = username.strip()
        qry = "SELECT * FROM users WHERE LOWER(email) = LOWER(%s)"
        with self.__connection.cursor() as curr:
            curr.execute("SELECT username FROM users")
            all_users = curr.fetchall()
            print("Usernames in DB:", all_users)

            curr.execute(qry, (username,))
            res = curr.fetchone()
            print("Query result:", res)

            if res is None:
                return None
            new_user = User(res[0], res[1], res[2], res[3], res[4])
            return new_user
        
    def get_user_by_id(self, user_id):
        qry = "SELECT * FROM users WHERE user_id = %s"
        with self.__connection.cursor() as curr:
            curr.execute(qry, (user_id,))
            res = curr.fetchone()
            if res is None:
                return None
            return User(res[0], res[1], res[2], res[3], res[4])


    def verify_password(self, email, password):
        """ Verifies user credentials """
        user = self.get_user(email)
        if user:
            return bcrypt.check_password_hash(user[3], password)
        return False  
