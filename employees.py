from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import sqlite3
import os
import time
from tkcalendar import DateEntry


class EmployeeManagementSection:
    def __init__(self,root):
        self.root=root
        self.root.title("Kumar Cars | Employee Management")
        self.root.geometry("1366x668+0+30")
        self.root.config(bg="white")
        self.root.resizable(False,False)
        self.root.focus_force()
        self.root.grab_set()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        # ================ Image ======================
        # img1
        image_path = os.path.join(os.path.dirname(__file__), "images/employee.jpg")
        try:
            self.img1 = Image.open(r"images/employee.jpg").resize((400, 300), Image.Resampling.LANCZOS)
            self.img1 = ImageTk.PhotoImage(self.img1)
        except Exception as e:
            self.img1 = None  # Assign a default image or handle the error
            print(f"Error loading image: {e}")

        self.lbl_img1=Label(self.root,image=self.img1,bd=0,borderwidth=0,relief=RAISED,bg="white")
        self.lbl_img1.place(x=960,y=50)

        # ============ Text Variables ==================
        self.empid_var=StringVar(value="EMP")
        self.ename_var=StringVar()
        self.mobile_var=StringVar()
        self.gender_var=StringVar()
        self.idtype_var=StringVar()
        self.idno_var=StringVar()
        self.deisgnation_var=StringVar()
        self.exp_var=StringVar()
        self.salary_var=StringVar()
        self.marital_var=StringVar()
        self.status_var=StringVar()

        # ====================== Main Title========================
        lblTitle=Label(self.root,text="EMPLOYEE MANAGEMENT",font=("verdana",20,"bold"),bg="#DC7633",fg="white")
        lblTitle.place(x=0,y=0,relwidth=1)
        
        # ====================== Date and Time========================
        self.lbldateTime=Label(self.root,text="time",font=("times new roman",12,"bold"),fg="white",bg="#26286c")
        self.lbldateTime.place(x=0,y=40,relwidth=1)

        # ====================Labels And Entries ======================

        # empid
        lblempid=Label(self.root,text="Employee ID",font=("Constantia",12,"bold"),bg="white")
        lblempid.place(x=10,y=90)

        self.entryempid=Entry(self.root,textvariable=self.empid_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        self.entryempid.place(x=120,y=90,width=100,height=20)

        # name
        lblname=Label(self.root,text="Employee Name",font=("Constantia",12,"bold"),bg="white")
        lblname.place(x=230,y=90)

        entryname=Entry(self.root,textvariable=self.ename_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryname.place(x=370,y=90,width=200,height=20)

        # mobile
        lblmobile=Label(self.root,text="Mobile No",font=("Constantia",12,"bold"),bg="white")
        lblmobile.place(x=580,y=90)

        entrymobile=Entry(self.root,textvariable=self.mobile_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entrymobile.place(x=670,y=90,width=110,height=20)

        # gender
        lblgender=Label(self.root,text="Gender",font=("Constantia",12,"bold"),bg="white")
        lblgender.place(x=790,y=90)

        entrygender=ttk.Combobox(self.root,textvariable=self.gender_var,font=("times new roman",11,"bold"),foreground="#2A344F",state="readonly",justify=CENTER)
        entrygender["values"]=("Select","Male","Female","Others")
        entrygender.current(0)
        entrygender.place(x=870,y=90,width=110,height=20)

        # idtype
        lblidtype=Label(self.root,text="ID Type",font=("Constantia",12,"bold"),bg="white")
        lblidtype.place(x=10,y=130)

        entryidtype=ttk.Combobox(self.root,textvariable=self.idtype_var,font=("times new roman",11,"bold"),foreground="#100D4D",justify=CENTER,state="readonly")
        entryidtype["values"]=("Select", "Aadhar Card", "PAN Card","Driving License","Passport", "Voter ID", "Others")
        entryidtype.current(0)
        entryidtype.place(x=80,y=130,width=100,height=20)

        # idno
        lblidno=Label(self.root,text="ID Number",font=("Constantia",12,"bold"),bg="white")
        lblidno.place(x=190,y=130)

        entryidno=Entry(self.root,textvariable=self.idno_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryidno.place(x=290,y=130,width=150,height=20)

        # dob
        lbldob=Label(self.root,text="Date of Birth",font=("Constantia",12,"bold"),bg="white")
        lbldob.place(x=450,y=130)
        
        self.entryDOB=DateEntry(self.root,font=("times new roman",10,"bold"),relief=SOLID,foreground="white",justify=CENTER,date_pattern='dd-mm-yyyy')
        self.entryDOB.place(x=570,y=130,width=100,height=20)
        self.entryDOB.set_date('01-01-2000')

        # designation
        lbldesignation=Label(self.root,text="Designation",font=("Constantia",12,"bold"),bg="white")
        lbldesignation.place(x=680,y=130)

        entrydesignation=Entry(self.root,textvariable=self.deisgnation_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entrydesignation.place(x=790,y=130,width=190,height=20)

        # doj
        lbldoj=Label(self.root,text="Date of Joining",font=("Constantia",12,"bold"),bg="white")
        lbldoj.place(x=10,y=170)

        self.entryDOJ=DateEntry(self.root,font=("times new roman",10,"bold"),relief=SOLID,foreground="white",justify=CENTER,date_pattern='dd-mm-yyyy')
        self.entryDOJ.place(x=140,y=170,width=100,height=20)
        self.entryDOJ.set_date('01-01-2000')

        # exp
        lblexp=Label(self.root,text="Experience",font=("Constantia",12,"bold"),bg="white")
        lblexp.place(x=250,y=170)

        entryexp=ttk.Combobox(self.root,textvariable=self.exp_var,font=("times new roman",11,"bold"),foreground="black",state="readonly",justify=CENTER)
        entryexp["values"]=("Select","Fresher","< 3 Year","< 5 Years", "> 5 Years")
        entryexp.current(0)
        entryexp.place(x=350,y=170,width=100,height=20)

        # salary
        lblsalary=Label(self.root,text="Salary",font=("Constantia",12,"bold"),bg="white")
        lblsalary.place(x=460,y=170)

        entrysalary=Entry(self.root,textvariable=self.salary_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entrysalary.place(x=520,y=170,width=100,height=20)

        # marital
        lblmarital=Label(self.root,text="Marital Status",font=("Constantia",12,"bold"),bg="white")
        lblmarital.place(x=630,y=170)

        entrymarital=ttk.Combobox(self.root,textvariable=self.marital_var,font=("times new roman",11,"bold"),foreground="#100D4D",justify=CENTER,state="readonly")
        entrymarital["values"]=("Select","Unmarried","Married")
        entrymarital.current(0)
        entrymarital.place(x=750,y=170,width=80,height=20)

        # status
        lblstatus=Label(self.root,text="Status",font=("Constantia",12,"bold"),bg="white")
        lblstatus.place(x=840,y=170)

        entrystatus=ttk.Combobox(self.root,textvariable=self.status_var,font=("times new roman",11,"bold"),foreground="#100D4D",justify=CENTER,state="readonly")
        entrystatus["values"]=("Select","Active","Inactive")
        entrystatus.current(0)
        entrystatus.place(x=900,y=170,width=80,height=20)

        # PresentAddress
        lblPresentAddress=Label(self.root,text="Present Address:",font=("Constantia",12,"bold"),bg="white")
        lblPresentAddress.place(x=10,y=210)

        self.entryPresentAddress=Text(self.root,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D")
        self.entryPresentAddress.place(x=10,y=240,width=250,height=60)

        # PermanentAddress
        lblPermanentAddress=Label(self.root,text="Permanent Address:",font=("Constantia",12,"bold"),bg="white")
        lblPermanentAddress.place(x=300,y=210)

        self.entryPermanentAddress=Text(self.root,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D")
        self.entryPermanentAddress.place(x=300,y=240,width=250,height=60)

        # # ======================= Buttons ====================

        # Add
        btnAdd=Button(self.root,command=self.add_data,text="Add Employee",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#229954")
        btnAdd.place(x=600,y=210,width=170,height=35)

        # Update
        btnUpdate=Button(self.root,command=self.update,text="Update Employee",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#F5B041")
        btnUpdate.place(x=800,y=210,width=170,height=35)

        # Delete
        btnDelete=Button(self.root,command=self.delete_data,text="Delete Employee",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#F51B1B",fg="white")
        btnDelete.place(x=600,y=260,width=170,height=35)
       
        # Clear
        btnClear=Button(self.root,command=self.clear,text="Clear Employee",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#566573")
        btnClear.place(x=800,y=260,width=170,height=35)

        # Search Frame
        # ====================== Search Frame =====================
        search_frame=Frame(self.root,relief=SOLID,bd=1,bg="white")
        search_frame.place(x=10,y=310,width=1330,height=40)

        # Search By EmployeeID
        searchLabelEmployeeID=Label(search_frame,text="Search By | Employee ID",font=("verdana",10,"bold"),bg="white")
        searchLabelEmployeeID.place(x=5,y=8)

        self.var_search_EmployeeID=StringVar()
        entrySearchByEmployeeID=Entry(search_frame,textvariable=self.var_search_EmployeeID,font=("verdana",10),bd=1,relief=SOLID,width=15)
        entrySearchByEmployeeID.place(x=200,y=9)
        entrySearchByEmployeeID.bind("<Key>",self.search_EmpID)

        #  Search By Name
        searchLabelName=Label(search_frame,text="Name",font=("verdana",10,"bold"),bg="white")
        searchLabelName.place(x=330,y=8)

        self.var_search_Name=StringVar()
        entrySearchByName=Entry(search_frame,textvariable=self.var_search_Name,font=("verdana",10),bd=1,relief=SOLID,width=15)
        entrySearchByName.place(x=390,y=9)
        entrySearchByName.bind("<Key>",self.search_Name)

        #  Search By Mobile
        searchLabelMobile=Label(search_frame,text="Mobile",font=("verdana",10,"bold"),bg="white")
        searchLabelMobile.place(x=520,y=8)

        self.var_search_Mobile=StringVar()
        entrySearchByMobile=Entry(search_frame,textvariable=self.var_search_Mobile,font=("verdana",10),bd=1,relief=SOLID,width=15)
        entrySearchByMobile.place(x=590,y=9)
        entrySearchByMobile.bind("<Key>",self.search_Mobile)

        #  Search By Designation
        searchLabelDesignation=Label(search_frame,text="Designation",font=("verdana",10,"bold"),bg="white")
        searchLabelDesignation.place(x=730,y=8)

        self.var_search_Designation=StringVar()
        entrySearchByDesignation=Entry(search_frame,textvariable=self.var_search_Designation,font=("verdana",10),bd=1,relief=SOLID,width=15)
        entrySearchByDesignation.place(x=830,y=9)
        entrySearchByDesignation.bind("<Key>",self.search_Designation)

        #  Search By Status
        searchLabelStatus=Label(search_frame,text="Status",font=("verdana",10,"bold"),bg="white")
        searchLabelStatus.place(x=960,y=8)

        self.var_search_Status=StringVar()
        entrySearchByStatus=Entry(search_frame,textvariable=self.var_search_Status,font=("verdana",10),bd=1,relief=SOLID,width=15)
        entrySearchByStatus.place(x=1030,y=9)
        entrySearchByStatus.bind("<Key>",self.search_Status)

        # Show All
        btnClear=Button(search_frame,command=self.show_data,text="Show All",font=("verdana",8,"bold"),border=0,relief=RIDGE,bd=0,activebackground="#34495E",bg="#34495E",fg="white",cursor="hand2")
        btnClear.place(x=1170,y=9,width=150,height=20)

        # ===================== Treeview Table ========================

        treeFrame=Frame(self.root,relief=RIDGE,bd=2,bg="white")
        treeFrame.place(x=10,y=360,width=1330,height=300)

        self.lblTitle=Label(treeFrame,text="TEACHING STAFF DETAILS []",font=("verdana",10,"bold"),bg="#2874A6",fg="white")
        self.lblTitle.pack(side=TOP,fill=X)


        scrollx=ttk.Scrollbar(treeFrame,orient=HORIZONTAL)
        scrolly=ttk.Scrollbar(treeFrame,orient=VERTICAL)

        self.empTable=ttk.Treeview(treeFrame,columns=("eid","ename","mobile","gender","idtype","idno","dob","desig","doj","experi","salary","marital","status","present","permanent"),xscrollcommand=scrollx.set,yscrollcommand=scrolly.set)

        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)

        scrollx.config(command=self.empTable.xview)
        scrolly.config(command=self.empTable.yview)

        self.empTable.heading("eid",text="Emp ID")
        self.empTable.heading("ename",text="Employee Name")
        self.empTable.heading("mobile",text="Mobile")
        self.empTable.heading("gender",text="Gender")
        self.empTable.heading("idtype",text="ID Type")
        self.empTable.heading("idno",text="ID Number")
        self.empTable.heading("dob",text="Date of Birth")
        self.empTable.heading("desig",text="Designation")
        self.empTable.heading("doj",text="Date of Joining")
        self.empTable.heading("experi",text="Experience")
        self.empTable.heading("salary",text="Salary")
        self.empTable.heading("marital",text="Marital Status")
        self.empTable.heading("status",text="Status")
        self.empTable.heading("present",text="Present")
        self.empTable.heading("permanent",text="Permanent")

        self.empTable["show"]="headings"

        self.empTable.column("eid",width=100,anchor=CENTER)
        self.empTable.column("ename",width=100,anchor=CENTER)
        self.empTable.column("mobile",width=100,anchor=CENTER)
        self.empTable.column("gender",width=100,anchor=CENTER)
        self.empTable.column("idtype",width=100,anchor=CENTER)
        self.empTable.column("idno",width=100,anchor=CENTER)
        self.empTable.column("dob",width=100,anchor=CENTER)
        self.empTable.column("desig",width=100,anchor=CENTER)
        self.empTable.column("doj",width=100,anchor=CENTER)
        self.empTable.column("experi",width=100,anchor=CENTER)
        self.empTable.column("salary",width=100,anchor=CENTER)
        self.empTable.column("marital",width=100,anchor=CENTER)
        self.empTable.column("status",width=100,anchor=CENTER)
        self.empTable.column("present",width=100,anchor=CENTER)
        self.empTable.column("permanent",width=100,anchor=CENTER)

        self.empTable.pack(fill=BOTH,expand=1)

        self.empTable.bind("<ButtonRelease-1>",self.get_cursor)

        self.show_data()

        self.tree_view_update()
        
        self.datetime_update()

# ========================== Functionality =====================

    def datetime_update(self):
            date_=time.strftime("%d-%m-%Y (%A)")
            time_=time.strftime("%r")
            self.lbldateTime.config(text=f"Date: {str(date_)}\t\t\t\tTime: {str(time_)}")
            self.lbldateTime.after(200,self.datetime_update)
# Add Data
    def add_data(self):
        if self.empid_var.get().strip() == "":
            messagebox.showerror("Error", "Please enter a unique Employee ID", parent=self.root)
        elif self.ename_var.get().strip() == "":
            messagebox.showerror("Error", "Please enter the Employee Name", parent=self.root)
        elif self.mobile_var.get().strip() == "" or len(self.mobile_var.get().strip()) != 10:
            messagebox.showerror("Error", "Please enter a valid Mobile Number of 10 digits", parent=self.root)
        elif not self.mobile_var.get().isdigit():
            messagebox.showerror("Error", "Mobile number should only contain digits", parent=self.root)
        elif self.gender_var.get() == "Select":
            messagebox.showerror("Error", "Please select the Gender of the Employee", parent=self.root)
        elif self.idtype_var.get() == "Select":
            messagebox.showerror("Error", "Please select the ID Type", parent=self.root)
        elif self.idno_var.get().strip() == "":
            messagebox.showerror("Error", "Please enter the ID Number", parent=self.root)
        elif self.entryDOB.get().strip() == "":
            messagebox.showerror("Error", "Please enter the Date of Birth", parent=self.root)
        elif self.deisgnation_var.get().strip() == "":
            messagebox.showerror("Error", "Please enter the Designation of the Employee", parent=self.root)
        elif self.entryDOJ.get().strip() == "":
            messagebox.showerror("Error", "Please enter the Date of Joining", parent=self.root)
        elif self.exp_var.get() == "Select":
            messagebox.showerror("Error", "Please select the Experience of the Employee", parent=self.root)
        elif self.salary_var.get().strip() == "":
            messagebox.showerror("Error", "Please enter the Salary of the Employee", parent=self.root)
        elif self.marital_var.get() == "Select":
            messagebox.showerror("Error", "Please select the Marital Status", parent=self.root)
        elif self.status_var.get() == "Select":
            messagebox.showerror("Error", "Please select the Status of the Employee (Active or Inactive)", parent=self.root)
        else:
            try:
                with sqlite3.connect(database=r'system.db') as con:
                    cur = con.cursor()
                    cur.execute("SELECT * FROM employees WHERE Emp_ID=?", (self.empid_var.get().strip(),))
                    row = cur.fetchone()
                    
                    if row is not None:
                        messagebox.showwarning("Error", "Employee ID already exists, try another ID", parent=self.root)
                    else:
                        confirm = messagebox.askyesno(
                            "Add Employee", 
                            f"Are you sure you want to add '{self.ename_var.get().strip()}' to the list?",
                            parent=self.root
                        )
                        if confirm:
                            cur.execute("""
                                INSERT INTO employees (
                                    Emp_ID, Emp_Name, Mobile, Gender, ID_Type, ID_Number, DOB, 
                                    Designation, DOJ, Experience, Salary, Marital_Status, Status, 
                                    Present, Permanent
                                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                            """, (
                                self.empid_var.get().strip(),
                                self.ename_var.get().strip(),
                                self.mobile_var.get().strip(),
                                self.gender_var.get(),
                                self.idtype_var.get(),
                                self.idno_var.get().strip(),
                                self.entryDOB.get().strip(),
                                self.deisgnation_var.get().strip(),
                                self.entryDOJ.get().strip(),
                                self.exp_var.get(),
                                self.salary_var.get().strip(),
                                self.marital_var.get(),
                                self.status_var.get(),
                                self.entryPresentAddress.get('1.0', END).strip(),
                                self.entryPermanentAddress.get('1.0', END).strip()
                            ))
                            con.commit()
                            self.show_data()
                            messagebox.showinfo(
                                "Success", 
                                f"Employee '{self.ename_var.get().strip()}' added successfully", 
                                parent=self.root
                            )
                            self.clear()    
            except Exception as es:
                messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)
                
    def update(self):
        if self.empid_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Unique Employee ID", parent=self.root)
        # Other validation checks remain unchanged
        else:
            try:
                with sqlite3.connect(database=r'system.db') as con:
                    cur = con.cursor()
                    
                    update = messagebox.askyesno("Update", f"Are you sure to Update Information of '{self.ename_var.get()}'?", parent=self.root)
                    if update:
                        cur.execute(
                            "UPDATE employees SET Emp_Name=?, Mobile=?, Gender=?, ID_Type=?, ID_Number=?, DOB=?, "
                            "Designation=?, DOJ=?, Experience=?, Salary=?, Marital_Status=?, Status=?, Present=?, Permanent=? "
                            "WHERE Emp_ID=?",
                            (
                                self.ename_var.get(),
                                self.mobile_var.get(),
                                self.gender_var.get(),
                                self.idtype_var.get(),
                                self.idno_var.get(),
                                self.entryDOB.get(),
                                self.deisgnation_var.get(),
                                self.entryDOJ.get(),
                                self.exp_var.get(),
                                self.salary_var.get(),
                                self.marital_var.get(),
                                self.status_var.get(),
                                self.entryPresentAddress.get('1.0', 'end-1c').strip(),
                                self.entryPermanentAddress.get('1.0', 'end-1c').strip(),
                                self.empid_var.get()
                            )
                        )
                        con.commit()
                        
                        messagebox.showinfo("Updated", "Information Updated Successfully", parent=self.root)
                        self.clear()
                        self.show_data()  # Ensure show_data is defined correctly
                        
            except Exception as es:
                messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)

                
    # Delete Data
    def delete_data(self):
        if self.empid_var.get() == "":
            messagebox.showwarning("Error", "Employee ID is required", parent=self.root)
        else:
            try:
                with sqlite3.connect(database=r'system.db') as con:
                    cur = con.cursor()
                    cur.execute("SELECT * FROM employees WHERE Emp_ID = ?", (self.empid_var.get(),))
                    row = cur.fetchone()
                    if row is None:
                        messagebox.showwarning("Error", "No Employee Present with this Employee ID", parent=self.root)
                    else:
                        delete = messagebox.askyesno("Delete", f"Are you sure you want to delete the information of '{self.ename_var.get()}'?", parent=self.root)
                        if delete:
                            cur.execute("DELETE FROM employees WHERE Emp_ID = ?", (self.empid_var.get(),))
                            con.commit()  # Ensure data is committed

                            messagebox.showinfo("Success", f"Employee '{self.ename_var.get()}' with Employee ID '{self.empid_var.get()}' deleted successfully", parent=self.root)

                            self.clear()
                            self.show_data()  # Refresh data after deletion
                            self.root.update()  # Force GUI to update

            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)



# Show Data
    def show_data(self):
        try:
            with sqlite3.connect(database=r'system.db') as con:
                cur = con.cursor()
                cur.execute("SELECT * FROM employees")
                data = cur.fetchall()
                self.empTable.delete(*self.empTable.get_children())  # Clear existing table
                if data:
                    for row in data:
                        self.empTable.insert("", END, values=row)
                self.tree_view_update()
                self.Clear_Search()
        except Exception as es:
            messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)



    def get_cursor(self, event=""):
        try:
            row = self.empTable.focus()
            content = self.empTable.item(row)
            data = content.get("values", [])

            if len(data) >= 15:
                self.empid_var.set(data[0])
                self.ename_var.set(data[1])
                self.mobile_var.set(data[2])
                self.gender_var.set(data[3])
                self.idtype_var.set(data[4])
                self.idno_var.set(data[5])
                self.entryDOB.set_date(data[6])
                self.deisgnation_var.set(data[7])
                self.entryDOJ.set_date(data[8])
                self.exp_var.set(data[9])
                self.salary_var.set(data[10])
                self.marital_var.set(data[11])
                self.status_var.set(data[12])
                self.entryPresentAddress.delete('1.0', END)
                self.entryPresentAddress.insert(END, data[13])
                self.entryPermanentAddress.delete('1.0', END)
                self.entryPermanentAddress.insert(END, data[14])
                self.entryempid.config(state="readonly")
                
        except (IndexError, TypeError, ValueError):
            pass

# Clear
    def clear(self):
        self.empid_var.set("EMP")
        self.ename_var.set("")
        self.mobile_var.set("")
        self.gender_var.set("Select")
        self.idtype_var.set("Select")
        self.idno_var.set("")
        self.entryDOB.set_date("01/01/2000")
        self.deisgnation_var.set("")
        self.entryDOJ.set_date("01/01/2000")
        self.exp_var.set("Select")
        self.salary_var.set("")
        self.marital_var.set("Select")
        self.status_var.set("Select")
        self.entryPresentAddress.delete('1.0',END)
        self.entryPermanentAddress.delete('1.0',END)
        self.entryempid.config(state="normal")
        self.show_data()

# Clear_Search
    def Clear_Search(self):
        self.var_search_EmployeeID.set("")
        self.var_search_Name.set("")
        self.var_search_Mobile.set("")
        self.var_search_Designation.set("")
        self.var_search_Status.set("")


# ====================== Search ========================
    # Search EmpID
    def search_EmpID(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from employees where Emp_ID LIKE '%"+self.var_search_EmployeeID.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.empTable.delete(*self.empTable.get_children())
                for i in row:
                    self.empTable.insert("",END,values=i)
            else:
                self.empTable.delete(*self.empTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)
    
    # Search Name
    def search_Name(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from employees where Emp_Name LIKE '%"+self.var_search_Name.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.empTable.delete(*self.empTable.get_children())
                for i in row:
                    self.empTable.insert("",END,values=i)
            else:
                self.empTable.delete(*self.empTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)


    # Search Mobile
    def search_Mobile(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from employees where Mobile LIKE '%"+self.var_search_Mobile.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.empTable.delete(*self.empTable.get_children())
                for i in row:
                    self.empTable.insert("",END,values=i)
            else:
                self.empTable.delete(*self.empTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)

    # Search Designation
    def search_Designation(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from employees where Designation LIKE '%"+self.var_search_Designation.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.empTable.delete(*self.empTable.get_children())
                for i in row:
                    self.empTable.insert("",END,values=i)
            else:
                self.empTable.delete(*self.empTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)

    # Search Status
    def search_Status(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from employees where Status LIKE '%"+self.var_search_Status.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.empTable.delete(*self.empTable.get_children())
                for i in row:
                    self.empTable.insert("",END,values=i)
            else:
                self.empTable.delete(*self.empTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)

    def tree_view_update(self):
        self.lblTitle.config(text=f"EMPLOYEES DETAILS [{str(len(self.empTable.get_children()))}]")
        self.lblTitle.after(200,self.tree_view_update)
        
    def on_close(self):
        if messagebox.askokcancel("Exit", "Do you really want to exit?",parent=self.root):
            self.root.destroy()




if __name__=="__main__":
    root=Tk()
    object=EmployeeManagementSection(root)
    root.mainloop()