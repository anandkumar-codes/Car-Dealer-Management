import sqlite3

def creat_db():
    con=sqlite3.connect(database="system.db")
    cur=con.cursor()
    
    cur.execute("CREATE TABLE IF NOT EXISTS seller(Vehicle_No TEXT PRIMARY KEY,Date text,Name text,Care_Of text,ID_Type text,ID_Number text,Mobile text,Address text,Vehicle_Name text,Model text,Mfg text,Fuel text,Finance_Details text,Finance_Amount integer,Finance_Balance integer,Chassis text,Engine text,CC text,Wheel_base text,Seating text,Weight text,Color text,Registration_Date text,Valid_Upto text,Tax text,Insurance_Company text,Valid_From text,Valid_To text,Vehicle_Amount integer,Advance integer,Balance integer,Reference_Name text,Reference_Co text,Ref_Mobile text,Ref_Address text)")
    con.commit()
    
    cur.execute("CREATE TABLE IF NOT EXISTS buyer(Vehicle_Number TEXT PRIMARY KEY,Date text,Buyer_Name text,Care_of text,ID_Type text,ID_Number text,Mobile text,Address text,Amount integer,Advance integer,Balance integer,RName text,RCareOf text,RMobile text,RAddress text)")
    con.commit()
    
    cur.execute("CREATE TABLE IF NOT EXISTS employees(Emp_ID TEXT PRIMARY KEY,Emp_Name text,Mobile text,Gender text,ID_Type text,ID_Number text,DOB text,Designation text,DOJ text,Experience text,Salary text,Marital_Status text,Status text,Present text,Permanent text)")
    con.commit()


    cur.execute("CREATE TABLE IF NOT EXISTS salarydetails(Reference_ID text PRIMARY KEY,Emp_ID text,Emp_Name text,Mobile text,Original_Salary integer,Current_Salary integer,Month text,Year text)")
    con.commit()

    cur.execute("CREATE TABLE IF NOT EXISTS expenses(Expense_ID text PRIMARY KEY,Date text,Expense_On text,Amount integer,Description text)")
    con.commit()
    
    cur.execute("CREATE TABLE IF NOT EXISTS register(Mobile text PRIMARY KEY,Name text,Role text,DOJ text,SecurityQ text,SecurityA text,Password text)")
    con.commit()





creat_db()