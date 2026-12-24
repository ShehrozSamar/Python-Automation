import mysql.connector


mydb = mysql.connector.connect(host="192.168.247.133",user="python.connection",password="shahroz123",database="shahroz")

###########sql connection create object

cur = mydb.cursor()


######### fetching data

sql = """  select * from Friends_details  """


#########exectue data

cur.execute(sql)
result = cur.fetchall()
for i in result:
    print(i)
mydb.close()
