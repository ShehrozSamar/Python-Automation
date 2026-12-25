from datetime import datetime

import mysql.connector
from datetime import datetime


def create_connection():
    # a=input("Enter your name")
    # b=input("Enter your fathername")
    # c=input("Enter the working")
    # d=input("Enter the study details")
    # e=input("Enter your username")
    # f=input("Enter your password")

    current = datetime.now()
    now = current.strftime("%Y-%m-%d %H:%M:%S")

    db = mysql.connector.connect(host="192.168.13.130",user="root",password=__import__("os").environ.get("DB_PASSWORD"),database="trainer_details")


    #create mysql to object
    cursor = db.cursor()

    #fetching data

    #sql = "insert into Friends_details(Name,Fathername,working,study_details,username,password,datetime) values(%s,%s,%s,%s,%s,%s,%s)"
    sql = "INSERT into trainer (lname,fname,course,design,datetime) value ('shahroz','samadddr','devops','AIOPS','2024-05-10')"
    #data= ['shahroz','new','new','yes','yes','yes','2024-04-12']

    #executing data

    cursor.execute(sql)
    db.commit()
    cursor.close()

create_connection()

print("Sir process done ! Succesfully")