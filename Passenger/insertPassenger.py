import pymysql
def insertpassenger(passengerId,name,age,passportNumber):
    connection = pymysql.connect(host='localhost',port=3306,user='root',password='root',db='rays')
    q1 = 'insert into Passenger values(%s,%s,%s,%s)'
    data = (passengerId,name,age,passportNumber)
    cursor = connection.cursor()
    cursor.execute(q1,data)
    connection.commit()
    connection.close()
    print("Data inserted successfully")

insertpassenger(1,'Raj',35,'AB256')
insertpassenger(2,'Shyam',42,'CF362')
insertpassenger(3,'Khushi',21,'KG792')
insertpassenger(4,'Sanyam',19,'SJ817')
insertpassenger(5,'Ishika',24,'IH812')
