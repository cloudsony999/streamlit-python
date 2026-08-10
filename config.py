import mysql.connector as m


conn=m.connect(
    host="localhost",
    user="root",
    password='root',
    database='deptemp'
)

# print(f"my connection is ready {conn}")

def supply_con():
    '''
    This function will return the connection only
    if its connected to the mysql database deptemp
    '''
    if conn.is_connected():
        return conn