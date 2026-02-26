import pymysql
connection = pymysql.connect(host='localhost',port=3306,user='root',password='root',db='rays')
q1 = 'create table Passenger(passengerId int, name varchar(60), age int, passportNumber varchar(30))'
cursor = connection.cursor()
cursor.execute(q1)
connection.commit()
connection.close()
print("Passenger table created successfully")