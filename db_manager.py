import psycopg2
from psycopg2 import errors

class Database:

    def __init__(self):
        self.conn = psycopg2.connect(
            dbname="flask_user_details",
            user="postgres",
            password="123654789",
            host="localhost",
            port="5432"
        )
        self.conn.autocommit = True

    def insert_(self,name,email,password):
        cur = self.conn.cursor()
        try:
            query = "INSERT INTO user_details (name, email, password) VALUES (%s, %s, %s)"
            cur.execute(query, (name,email,password))
            return 1
        except errors.UniqueViolation:
            self.conn.rollback()
            return 0 #user already exists
        finally:
            cur.close()
    
    def search_(self, email, password):
        #Checks if user exists with password
        cur = self.conn.cursor()
        try:
            query = "SELECT password FROM user_details WHERE email=%s"
            cur.execute(query, (email,))
            result=cur.fetchone()

            if result: #user-found
                if result[0] == password:
                    return 1
                else:
                    return -1 #password incorrect
            else:
                return 0 #email does not exist
        finally:
            cur.close()



    
        
"""
 You can use the below code if you don't want to implement the database connection. Alternative, you can use file -->users.json.
 That will temperoraly mimic as database. 
"""
"""
import json
import os

class Database:

    def insert(self, name, email, password):
        if os.path.exists('users.json'):
            with open('users.json','r') as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    data = {}
        
        else:
            data = {}
        
        if email in data:
             return 0
        else:
            with open('users.json','w') as wf:
                    data[email] = [name,password]
                    json.dump(data, wf, indent=4)
                    return 1


    def search(self, email, password):
        if not os.path.exists('users.json'):
            return 0
        
        with open('users.json','r') as rf:
                try:
                    data = json.load(rf)
                except json.JSONDecodeError:
                    return 0
                else:
                    if email in data:
                        if data[email][1] == password:
                            return 1
                        else:
                            return 0
                    else:
                        return 0
    """              


            