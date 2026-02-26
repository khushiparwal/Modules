import pymysql
def updatePassenger(name,passengerId):
    connection = pymysql.connect(host='localhost',port=3306,user='root',password='root',db='rays')
    q1 = 'update Passenger set name = %s where passengerId=%s'
    cursor = connection.cursor()
    data=(name,passengerId)
    cursor.execute(q1,data)
    connection.commit()
    connection.close()
    print("Passenger data updated successfully")

updatePassenger('Ram',1)