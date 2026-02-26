import pymysql

def deletepassenger(passengerId):
    connection = pymysql.connect(host='localhost',port=3306,user='root',password='root',db='rays')
    q1 = 'delete from Passenger where passengerId=%s'
    data = passengerId
    cursor = connection.cursor()
    cursor.execute(q1,data)
    connection.commit()
    connection.close()
    print("Data deleted successfully")

deletepassenger(2)