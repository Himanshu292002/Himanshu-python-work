import pymysql

mydb=pymysql.connect(
        host='localhost',
        user='root',
        password='nexrise'
)

cursor=mydb.cursor()
cursor.execute("create database poly")
mydb.commit()
cursor.close()
print("done")



