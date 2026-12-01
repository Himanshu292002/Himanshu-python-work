# import pymysql
 
# a=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise',
# )
# cursor=a.cursor()
# cursor.execute("create database class10")
# a.commit()
# cursor.close()
# print("done")

# import pymysql

# mydb=pymysql.connect(
#    host='localhost',
#    user='root',
#    password='nexrise',
#    database='class10'
# )
# cursor=mydb.cursor()
# a="create table employee(id int,name varchar(50),address varchar(50),salary int)"
# cursor.execute(a)
# a.commit()
# cursor.close()
# print("done")

# import pymysql

# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise',
#     database='class10'
# )
# cursor=mydb.cursor()
# a="insert into employee(id,name,address,salary)values(%s,%s,%s,%s)"
# id=int(input("enter id:"))
# name=input("enter name:")
# address=input("enter address:")
# salary=int(input("enter salary:"))

# values=(id,name,address,salary)
# cursor.execute(a,values)
# mydb.commit()
# cursor.close()
# print("done")
 
# import pymysql

# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise',
#     database='class10'
# )
# cursor=mydb.cursor()
# a="insert into employee(id,name,address,salary)values(%s,%s,%s,%s)"
# a1=(6,"kunal","yol",30000)
#a1=[(7,"riya","kangra",20000),(8,"manish","nagrota",40000)]
# cursor.executemany(a,a1)
# mydb.commit()
# cursor.close()
# print("done")

# import pymysql

# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise',
#     database='class10'
# )
# cursor=mydb.cursor()
# a="select * from employee"
# cursor.execute(a)
# result=cursor.fetchall()
# for i in result:
#     print(i)

# mydb.commit()
# cursor.close()
# print("done")

# import pymysql

# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise',
#     database='class10'
# )
# cursor=mydb.cursor()
# a="update employee set name='harsh' where id=7"
# cursor.execute(a)
# mydb.commit()
# cursor.close()
# print("done")


# import pymysql

# mydb=pymysql.connect(
#     host='localhost',
#     user='root',
#     password='nexrise',
#     database='class10'
# )
# cursor=mydb.cursor()
# a="delete from employee where id=7"
# cursor.execute(a)
# mydb.commit()
# cursor.close()
# print("done")
