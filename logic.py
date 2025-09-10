import sqlite3
from config import DATABASE 


class DB_Manager:
    def __init__(self, database):
        self.database = database
        
        
    def get_restaurant_info(self, business_id):
            conn = sqlite3.connect(self.database)
            with conn:
                cur = conn.cursor()
                cur.execute('''SELECT * FROM businesses
                            WHERE name=?
                            ORDER BY RANDOM
                            LIMIT 5''',(business_id))
                return cur.fetchall()
            
            
    def delete_restaurant(self, restaurant_name):
        conn = sqlite3.connect(self.database)
        with conn:
            cur = conn.cursor()
            cur.execute('''DELETE FROM businesses
                        WHERE name=?''', (restaurant_name))
            
            
    def add_restaurant(self, restaurant_name, restaurant_address, restaurant_city):
        conn = sqlite3.connect(self.database)
        with conn:
            cur = conn.cursor()
            cur.execute('INSERT INTO name, address, city VALUES(?, ?, ?) WHERE restaurant_name=?', (restaurant_name, restaurant_address, restaurant_city))
            
    
        
            
if __name__ == '__main__':
    manager = DB_Manager(DATABASE)

