import mysql.connector
def db_con_fun():
    return mysql.connector.connect(
    host="localhost",
    user="root",
    database="project",
    password="Pavan@123"
)
conn=db_con_fun()
curobj=conn.cursor()
print(curobj)
