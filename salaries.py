from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import sqlite3
import os
import time
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Spacer, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


class EmployeeSalarySection:
    def __init__(self,root):
        self.root=root
        self.root.title("Kumar Cars | Employee Salary Section")
        self.root.geometry("1366x668+0+30")
        self.root.config(bg="white")
        self.root.resizable(False,False)
        self.root.focus_force()
        self.root.grab_set()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        
        # ========== Text Variables ================
        self.refid_var=StringVar()
        self.empid_var=StringVar(value="EMP")
        self.empname_var=StringVar()
        self.mobile_var=StringVar()
        self.originalSalary_var=StringVar()
        self.designation_var=StringVar()
        self.currentSal_var=StringVar()
        self.month_var=StringVar()
        self.year_var=StringVar()
       
        # ================ Image ======================
        # img1
        image_path = os.path.join(os.path.dirname(__file__), "images/salary.jpg")
        try:
            self.img1 = Image.open(r"images/salary.jpg").resize((550, 300), Image.Resampling.LANCZOS)
            self.img1 = ImageTk.PhotoImage(self.img1)
        except Exception as e:
            self.img1 = None  # Assign a default image or handle the error
            print(f"Error loading image: {e}")

        self.lbl_img1=Label(self.root,image=self.img1,bd=0,borderwidth=0,relief=RAISED,bg="white")
        self.lbl_img1.place(x=900,y=340)
        
        # ====================== Main Title========================
        lblTitle=Label(self.root,text="EMPLOYEE SALARY MANAGEMENT",font=("verdana",20,"bold"),bg="#1b8576",fg="white")
        lblTitle.place(x=0,y=0,relwidth=1)
        
        # ====================== Date and Time========================
        self.lbldateTime=Label(self.root,text="time",font=("times new roman",12,"bold"),fg="white",bg="#26286c")
        self.lbldateTime.place(x=0,y=40,relwidth=1)
        
        # ====================Labels And Entries ======================
        
        # refid
        lblrefid=Label(self.root,text="*Reference ID",font=("Constantia",12,"bold"),bg="white",fg="#d11c10")
        lblrefid.place(x=10,y=90)

        entryrefid=Entry(self.root,textvariable=self.refid_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER,state="readonly")
        entryrefid.place(x=130,y=90,width=150,height=20)

        # empid
        lblempid=Label(self.root,text="Employee ID",font=("Constantia",12,"bold"),bg="white")
        lblempid.place(x=400,y=90)

        self.entryempid=Entry(self.root,textvariable=self.empid_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        self.entryempid.place(x=530,y=90,width=150,height=20)

        
        # empname
        lblempName=Label(self.root,text="Employee Name",font=("Constantia",12,"bold"),bg="white")
        lblempName.place(x=50,y=130)

        entryempName=Entry(self.root,textvariable=self.empname_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER,state="readonly")
        entryempName.place(x=190,y=130,width=150,height=20)
        
        # empMobile
        lblempMobile=Label(self.root,text="Mobile",font=("Constantia",12,"bold"),bg="white")
        lblempMobile.place(x=350,y=130)

        entryempMobile=Entry(self.root,textvariable=self.mobile_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#130D4D",justify=CENTER,state="readonly")
        entryempMobile.place(x=420,y=130,width=100,height=20)
        
        # empSalary
        lblempSalary=Label(self.root,text="Salary",font=("Constantia",12,"bold"),bg="white")
        lblempSalary.place(x=530,y=130)

        entryempSalary=Entry(self.root,textvariable=self.originalSalary_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER,state="readonly")
        entryempSalary.place(x=600,y=130,width=100,height=20)
        
        # Designation
        lblDesignation=Label(self.root,text="Designation",font=("Constantia",12,"bold"),bg="white")
        lblDesignation.place(x=720,y=130)

        entryDesignation=Entry(self.root,textvariable=self.designation_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER,state="readonly")
        entryDesignation.place(x=830,y=130,width=160,height=20)
        
        # CurrentSalary
        lblCurrentSalary=Label(self.root,text="Current Month Salary",font=("Constantia",12,"bold"),bg="white")
        lblCurrentSalary.place(x=10,y=170)

        entryCurrentSalary=Entry(self.root,textvariable=self.currentSal_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryCurrentSalary.place(x=200,y=170,width=100,height=20)
        
        # Month
        lblMonth=Label(self.root,text="Month",font=("Constantia",12,"bold"),bg="white")
        lblMonth.place(x=330,y=170)

        entryMonth=ttk.Combobox(self.root,textvariable=self.month_var,font=("times new roman",11,"bold"),justify=CENTER,state="readonly")
        entryMonth["values"]=('Select','January','February','March','April','May','June','July','August','September','October','November','December')
        entryMonth.current(0)
        entryMonth.place(x=400,y=170,width=200,height=20)
        
        # Year
        lblYear=Label(self.root,text="Year",font=("Constantia",12,"bold"),bg="white")
        lblYear.place(x=620,y=170)

        entryYear=Entry(self.root,textvariable=self.year_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryYear.place(x=680,y=170,width=100,height=20)
        
        # ============================ Buttons ========================
        
        # Fetch
        btnFetch=Button(self.root,text="Fetch Employee Details",command=self.fetch_data,font=("Constantia",10,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#229954",fg="white")
        btnFetch.place(x=700,y=90,width=170,height=20)
        
        # Add
        btnAdd=Button(self.root,command=self.add_salary_data,text="Add salary",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#229954")
        btnAdd.place(x=10,y=210,width=230,height=30)

        # Update
        btnUpdate=Button(self.root,command=self.update_salary_data,text="Update Salary",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#F5B041")
        btnUpdate.place(x=260,y=210,width=230,height=30)

        # Delete
        btnDelete=Button(self.root,command=self.delete_data,text="Delete Record",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#F51B1B",fg="white")
        btnDelete.place(x=510,y=210,width=230,height=30)
       
        # Clear
        btnClear=Button(self.root,command=self.clear,text="Clear Fields",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#566573",fg="white")
        btnClear.place(x=760,y=210,width=230,height=30)
        
        # Search Frame
        # ====================== Search Frame =====================
        search_frame=Frame(self.root,relief=SOLID,bd=1,bg="white")
        search_frame.place(x=10,y=250,width=980,height=40)

        # Search By EmpID
        searchLabelEmpID=Label(search_frame,text="Search By | Employee ID",font=("verdana",10,"bold"),bg="white")
        searchLabelEmpID.place(x=5,y=8)

        self.var_search_EmpID=StringVar()
        entrySearchByEmpID=Entry(search_frame,textvariable=self.var_search_EmpID,font=("verdana",10),bd=1,relief=SOLID,width=15)
        entrySearchByEmpID.place(x=200,y=9)
        entrySearchByEmpID.bind("<Key>",self.search_EmpID)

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
        entrySearchByMobile.place(x=620,y=9)
        entrySearchByMobile.bind("<Key>",self.search_Mobile)
        
        # Show All
        btnClear=Button(search_frame,command=self.show_data,text="Show All",font=("verdana",8,"bold"),border=0,relief=RIDGE,bd=0,activebackground="#34495E",bg="#34495E",fg="white",cursor="hand2")
        btnClear.place(x=770,y=9,width=170,height=20)
        
        # ==================== Report Generation Section ==========================================
        reportFrame=LabelFrame(self.root,text="SALARY REPORT GENERATION SECTION",font=("verdana",10,"bold",UNDERLINE),bg="white",fg="black",relief=SOLID,bd=1)
        reportFrame.place(x=1000,y=80,width=350,height=210)
        
        # From Date and To Date for Report Generation
        lblMandY=Label(reportFrame,text="Select By Month and Year",font=("verdana",8,"bold"),bg="#1a5276",fg="white")
        lblMandY.place(x=10,y=10)
        # Month
        self.repMonth_var=StringVar()
        lblMonth = Label(reportFrame, text="Month", font=("Verdana", 10, "bold"), bg="white")
        lblMonth.place(x=0, y=40)
        
        entryMonthSearch = ttk.Combobox(reportFrame,textvariable=self.repMonth_var, font=("times new roman",9,"bold"), width=15, background="#17a589", foreground="white",state="readonly",justify=CENTER)
        entryMonthSearch["values"]=('January','February','March','April','May','June','July','August','September','October','November','December')
        entryMonthSearch.place(x=60, y=40)

        # Year
        self.repYear_var=StringVar()
        lblYear = Label(reportFrame, text="Year", font=("Verdana", 10, "bold"), bg="white")
        lblYear.place(x=180, y=40)

        entryYear = Entry(reportFrame,textvariable=self.repYear_var, font=("times new roman",9,"bold"), width=15,relief=SOLID,bd=1,justify=CENTER)
        entryYear.place(x=230, y=40)

        # Generate Report Button 1
        btnGenerate1 = Button(reportFrame,command=self.generate_report1,font=("times new roman",9,"bold") ,text="Generate Report",bg="#229954",fg="white",
                                      relief=SOLID, bd=1,cursor="hand2")
        btnGenerate1.place(x=100, y=70,height=20,width=200)
        
        # From Employee ID
        lblEMPID=Label(reportFrame,text="Generate By Employee ID",font=("verdana",8,"bold"),bg="#1a5276",fg="white")
        lblEMPID.place(x=10,y=100)
        
        # empid
        self.repEmpid_var=StringVar()
        lblempidG = Label(reportFrame, text="Emp ID", font=("Verdana", 10, "bold"), bg="white")
        lblempidG.place(x=10, y=130)

        entryempidG = Entry(reportFrame,textvariable=self.repEmpid_var, font=("times new roman",9,"bold"), width=40,relief=SOLID,bd=1,justify=CENTER)
        entryempidG.place(x=80, y=130)
        
        # Generate Report Button 2
        btnGenerate2 = Button(reportFrame,command=self.generate_report2,font=("times new roman",9,"bold") ,text="Generate Report",bg="#f39c12",fg="white",
                                      relief=SOLID, bd=1,cursor="hand2")
        btnGenerate2.place(x=100, y=160,height=20,width=200)
        
        # ===================== Treeview Table ========================

        treeFrame=Frame(self.root,relief=RIDGE,bd=2,bg="white")
        treeFrame.place(x=10,y=300,width=980,height=350)

        self.lblTitle=Label(treeFrame,text="ALL EMPLOYEES SALARY DETAILS",font=("verdana",10,"bold"),bg="#2874A6",fg="white")
        self.lblTitle.pack(side=TOP,fill=X)


        scrollx=ttk.Scrollbar(treeFrame,orient=HORIZONTAL)
        scrolly=ttk.Scrollbar(treeFrame,orient=VERTICAL)

        self.salaryTable=ttk.Treeview(treeFrame,columns=("rid","empid","name","mobile","asalary","csalary","month","year"),xscrollcommand=scrollx.set,yscrollcommand=scrolly.set)

        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)

        scrollx.config(command=self.salaryTable.xview)
        scrolly.config(command=self.salaryTable.yview)

        self.salaryTable.heading("rid",text="Reference ID")
        self.salaryTable.heading("empid",text="Employee ID")
        self.salaryTable.heading("name",text="Name")
        self.salaryTable.heading("mobile",text="Mobile")
        self.salaryTable.heading("asalary",text="Actual Salary")
        self.salaryTable.heading("csalary",text="Current Salary")
        self.salaryTable.heading("month",text="Month")
        self.salaryTable.heading("year",text="Year")

        self.salaryTable["show"]="headings"

        self.salaryTable.column("rid",width=100,anchor=CENTER)
        self.salaryTable.column("empid",width=100,anchor=CENTER)
        self.salaryTable.column("name",width=100,anchor=CENTER)
        self.salaryTable.column("mobile",width=100,anchor=CENTER)
        self.salaryTable.column("asalary",width=100,anchor=CENTER)
        self.salaryTable.column("csalary",width=100,anchor=CENTER)
        self.salaryTable.column("month",width=100,anchor=CENTER)
        self.salaryTable.column("year",width=100,anchor=CENTER)

        self.salaryTable.pack(fill=BOTH,expand=1)

        self.salaryTable.bind("<ButtonRelease-1>",self.get_cursor)

        self.show_data()
        
        self.reference_id()
        
        self.datetime_update()
# ============================ Functionality ===============================

    def datetime_update(self):
        date_=time.strftime("%d-%m-%Y (%A)")
        time_=time.strftime("%r")
        self.lbldateTime.config(text=f"Date: {str(date_)}\t\t\t\tTime: {str(time_)}")
        self.lbldateTime.after(200,self.datetime_update)

    def reference_id(self):
        current_time = datetime.now().strftime('%H%M%S%d%m%y')
        self.refid_var.set(f"REF{current_time}")

    
    def fetch_data(self):
        try:
            db_path = os.path.join(os.getcwd(), 'system.db')
            with sqlite3.connect(db_path) as con:
                cur = con.cursor()
                cur.execute(
                    "SELECT Emp_Name, Mobile, Salary, Designation, Status FROM employees WHERE Emp_ID=?",
                    (self.empid_var.get(),)
                )
                row = cur.fetchone()

                if row:
                    emp_id = self.empid_var.get()
                    if row[4] == 'Inactive':
                        messagebox.showwarning("Warning", f"Employee ID {emp_id} is currently Inactive", parent=self.root)
                    else:
                        self.empname_var.set(row[0])
                        self.mobile_var.set(row[1])
                        self.originalSalary_var.set(row[2])
                        self.designation_var.set(row[3])
                        self.entryempid.config(state="readonly")
                else:
                    messagebox.showerror("Error", f"No record found for Employee ID {self.empid_var.get()}", parent=self.root)

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Error Due To: {str(e)}", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Unexpected Error: {str(e)}", parent=self.root)

            
    def show_data(self):
        try:
            db_path = os.path.join(os.getcwd(), 'system.db')
            with sqlite3.connect(db_path) as con:
                cur = con.cursor()
                cur.execute("SELECT * FROM salarydetails")
                rows = cur.fetchall()
                
                # ✅ Clear existing data in Treeview
                self.salaryTable.delete(*self.salaryTable.get_children())

                if rows:
                    for row in rows:
                        self.salaryTable.insert('', END, values=row)
                else:
                    messagebox.showinfo("Info", "No records found", parent=self.root)

                # ✅ Set cursor pointer to 'hand2' for better user experience
                self.salaryTable.config(cursor="hand2")
                self.var_search_EmpID.set("")
                self.var_search_Mobile.set("")
                self.var_search_Name.set("")

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Database error: {str(e)}", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}", parent=self.root)

            
    def get_cursor(self, event):
        try:
            cursor_row = self.salaryTable.focus()
            contents = self.salaryTable.item(cursor_row)
            row = contents.get('values')

            if row:
                self.refid_var.set(row[0])              # Reference ID
                self.empid_var.set(row[1])              # Employee ID
                self.empname_var.set(row[2])            # Employee Name
                self.mobile_var.set(row[3])             # Mobile
                self.originalSalary_var.set(row[4])     # Original Salary
                self.currentSal_var.set(row[5])         # Current Salary
                self.month_var.set(row[6])              # Month
                self.year_var.set(row[7])               # Year
                self.entryempid.config(state="readonly")
                

        except IndexError as e:
            messagebox.showerror("Error", f"Data retrieval failed: {str(e)}", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}", parent=self.root)
            
    def clear(self):
        try:
            self.refid_var.set("")              # Reference ID
            self.empid_var.set("EMP")           # Employee ID
            self.empname_var.set("")            # Employee Name
            self.mobile_var.set("")             # Mobile
            self.originalSalary_var.set("")     # Original Salary
            self.currentSal_var.set("")         # Current Salary
            self.month_var.set("Select")        # Month (Set to default value)
            self.year_var.set("")               # Year
            self.reference_id()
            self.entryempid.config(state="normal")
            self.designation_var.set("")
                

            # Optional: Clear selection from Treeview
            self.salaryTable.selection_remove(self.salaryTable.selection())

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while clearing fields: {str(e)}", parent=self.root)
       
    def add_salary_data(self):
        if not all([self.refid_var.get(),self.empid_var.get(), self.empname_var.get(), self.currentSal_var.get(), self.year_var.get()]) or self.month_var.get() == "Select":
            messagebox.showerror("Error", "Please fill all required fields correctly", parent=self.root)
            return

        try:
            # ✅ Check if current salary exceeds original salary
            try:
                current_sal = float(self.currentSal_var.get())
                original_sal = float(self.originalSalary_var.get())
                if current_sal > original_sal:
                    messagebox.showwarning("Error", "Current Salary cannot exceed Original Salary!", parent=self.root)
                    return
            except ValueError:
                messagebox.showerror("Error", "Invalid salary value. Please enter numeric values only.", parent=self.root)
                return

            with sqlite3.connect(database=r'system.db') as con:
                cur = con.cursor()

                # ✅ Check if Reference ID already exists
                cur.execute("SELECT * FROM salarydetails WHERE Reference_ID=?", (self.refid_var.get(),))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showwarning("Warning", "Reference ID already exists, try another number", parent=self.root)
                    return

                # ✅ Check if the same employee record already exists for the same month and year
                cur.execute("SELECT * FROM salarydetails WHERE Emp_ID=? AND Month=? AND Year=?", 
                            (self.empid_var.get(), self.month_var.get(), self.year_var.get()))
                existing_record = cur.fetchone()
                if existing_record:
                    messagebox.showwarning("Warning", 
                        f"Salary for Employee ID '{self.empid_var.get()}' already exists for {self.month_var.get()} {self.year_var.get()}",
                        parent=self.root)
                    return

                # ✅ Confirm before adding
                add = messagebox.askyesno("Add Salary Details", f"Are you sure you want to add Reference ID '{self.refid_var.get()}'?", parent=self.root)
                if add:
                    cur.execute("""
                        INSERT INTO salarydetails 
                        (Reference_ID, Emp_ID, Emp_Name, Mobile, Original_Salary, Current_Salary, Month, Year) 
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        self.refid_var.get(),
                        self.empid_var.get(),
                        self.empname_var.get(),
                        self.mobile_var.get(),
                        self.originalSalary_var.get(),
                        self.currentSal_var.get(),
                        self.month_var.get(),
                        self.year_var.get(),
                    ))
                    con.commit()

                    messagebox.showinfo("Success", f"Salary details for Reference ID '{self.refid_var.get()}' added successfully", parent=self.root)
                    self.clear()
                    self.show_data()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Database error: {str(e)}", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}", parent=self.root)

     
    def update_salary_data(self):
        if not all([self.empid_var.get(), self.empname_var.get(), self.currentSal_var.get(), self.year_var.get()]) or self.month_var.get() == "Select":
            messagebox.showerror("Error", "Please fill all required fields correctly", parent=self.root)
            return
        
        try:
            with sqlite3.connect(database=r'system.db') as con:
                cur = con.cursor()

                # ✅ Check if Reference ID exists
                cur.execute("SELECT * FROM salarydetails WHERE Reference_ID=?", (self.refid_var.get(),))
                row = cur.fetchone()
                if row is None:
                    messagebox.showwarning("Warning", f"Reference ID '{self.refid_var.get()}' not found", parent=self.root)
                    return
                
                # ✅ Check if the same employee record already exists for the same month and year (excluding current record)
                cur.execute("""
                    SELECT * FROM salarydetails 
                    WHERE Emp_ID=? AND Month=? AND Year=? AND Reference_ID !=?
                """, (
                    self.empid_var.get(),
                    self.month_var.get(),
                    self.year_var.get(),
                    self.refid_var.get()
                ))
                existing_record = cur.fetchone()
                if existing_record:
                    messagebox.showwarning(
                        "Warning", 
                        f"Salary for Employee ID '{self.empid_var.get()}' already exists for {self.month_var.get()} {self.year_var.get()}",
                        parent=self.root
                    )
                    return
                
                # ✅ Confirm before updating
                update = messagebox.askyesno(
                    "Update Salary Details", 
                    f"Are you sure you want to update Reference ID '{self.refid_var.get()}'?", 
                    parent=self.root
                )
                if update:
                    cur.execute("""
                        UPDATE salarydetails SET 
                            Emp_ID=?, Emp_Name=?, Mobile=?, Original_Salary=?, 
                            Current_Salary=?, Month=?, Year=? 
                        WHERE Reference_ID=?
                    """, (
                        self.empid_var.get(),
                        self.empname_var.get(),
                        self.mobile_var.get(),
                        self.originalSalary_var.get(),
                        self.currentSal_var.get(),
                        self.month_var.get(),
                        self.year_var.get(),
                        self.refid_var.get()
                    ))
                    con.commit()

                    messagebox.showinfo("Success", f"Salary details for Reference ID '{self.refid_var.get()}' updated successfully", parent=self.root)
                    self.clear() # Uncomment if you have a clear function
                    self.show_data() # Uncomment if you have a show_data function

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Database error: {str(e)}", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}", parent=self.root)
            
    def delete_data(self):
        if self.refid_var.get() == "":
            messagebox.showerror("Error", "Please select a record to delete", parent=self.root)
        else:
            try:
                with sqlite3.connect(database=r'system.db') as con:
                    cur = con.cursor()
                    cur.execute("SELECT * FROM salarydetails WHERE Reference_ID=?", (self.refid_var.get(),))
                    row = cur.fetchone()

                    if row is None:
                        messagebox.showerror("Error", "Invalid Reference ID", parent=self.root)
                    else:
                        confirm = messagebox.askyesno("Delete", f"Are you sure you want to delete Reference ID '{self.refid_var.get()}'?", parent=self.root)
                        if confirm:
                            cur.execute("DELETE FROM salarydetails WHERE Reference_ID=?", (self.refid_var.get(),))
                            con.commit()
                            messagebox.showinfo("Success", f"Record with Reference ID '{self.refid_var.get()}' deleted successfully", parent=self.root)
                            
                            self.show_data()   # Refresh the table after deletion
                            self.clear()       # Clear the form fields

            except sqlite3.Error as e:
                messagebox.showerror("Database Error", f"Database error: {str(e)}", parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", f"An error occurred: {str(e)}", parent=self.root)
                
# ====================== Search ========================
    # Search EmpID
    def search_EmpID(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from salarydetails where Emp_ID LIKE '%"+self.var_search_EmpID.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.salaryTable.delete(*self.salaryTable.get_children())
                for i in row:
                    self.salaryTable.insert("",END,values=i)
            else:
                self.salaryTable.delete(*self.salaryTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)
                
    # Search Name
    def search_Name(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from salarydetails where Emp_Name LIKE '%"+self.var_search_Name.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.salaryTable.delete(*self.salaryTable.get_children())
                for i in row:
                    self.salaryTable.insert("",END,values=i)
            else:
                self.salaryTable.delete(*self.salaryTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)
    
    # Search Mobile
    def search_Mobile(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from salarydetails where Mobile LIKE '%"+self.var_search_Mobile.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.salaryTable.delete(*self.salaryTable.get_children())
                for i in row:
                    self.salaryTable.insert("",END,values=i)
            else:
                self.salaryTable.delete(*self.salaryTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)

# ===================================================================
    def generate_report1(self):
        month = self.repMonth_var.get()
        year = self.repYear_var.get()

        if month == "" or year == "":
            messagebox.showerror("Error", "Please select both month and year", parent=self.root)
            return

        try:
            # Connect to database
            conn = sqlite3.connect("system.db")
            cursor = conn.cursor()

            # Fetch salary details
            query = "SELECT Reference_ID, Emp_ID, Emp_Name, Mobile, Original_Salary, Current_Salary FROM salarydetails WHERE Month = ? AND Year = ?"
            cursor.execute(query, (month, year))
            records = cursor.fetchall()
            conn.close()

            if not records:
                messagebox.showinfo("No Data", f"No salary details found for {month} {year}", parent=self.root)
                return

            # === Create Folder in the Script Directory ===
            current_dir = os.path.dirname(os.path.abspath(__file__))
            report_folder = os.path.join(current_dir, 'SalaryReports')
            if not os.path.exists(report_folder):
                os.makedirs(report_folder)

            # === Base File Name ===
            base_filename = f"Salary_Report_{month}_{year}.pdf"
            file_path = os.path.join(report_folder, base_filename)

            # ➡️ If file exists, add incrementing number in brackets before the file name
            counter = 1
            while os.path.exists(file_path):
                file_path = os.path.join(report_folder, f"D({counter})_{base_filename}")
                counter += 1

            # === Create PDF ===
            pdf = SimpleDocTemplate(file_path, pagesize=A4)
            elements = []

            # === Title and Date/Time Section ===
            styles = getSampleStyleSheet()
            now = datetime.now()
            formatted_date = now.strftime("%d-%m-%Y")
            formatted_time = now.strftime("%I:%M:%S %p (%A)")

            # Company Heading
            heading = Paragraph("<b><font size=16>KUMAR CARS</font></b>", styles["Title"])
            elements.append(heading)
            elements.append(Spacer(1, 10))

            # Report Date and Time with Labels
            date_label = Paragraph(f"<b>Date:</b> {formatted_date}", styles["Normal"])
            time_label = Paragraph(f"<b>Time:</b> {formatted_time}", styles["Normal"])
            elements.append(date_label)
            elements.append(time_label)
            elements.append(Spacer(1, 20))

            # Report Title
            report_title = Paragraph(f"<b><font size=12>Salary Report for {month} {year}</font></b>", styles["Normal"])
            elements.append(report_title)
            elements.append(Spacer(1, 20))

            # === Table Data ===
            table_data = [['Ref ID', 'Emp ID', 'Emp Name', 'Mobile', 'Original Salary', 'Current Salary']]
            for row in records:
                table_data.append(list(row))

            # === Auto-adjust Column Widths Based on Content ===
            col_widths = [max(len(str(row[i])) for row in table_data) * 7 for i in range(len(table_data[0]))]

            # === Create Table ===
            table = Table(table_data, colWidths=col_widths)
            table.setStyle(TableStyle([
                # ✅ Header Styling (white background)
                ('BACKGROUND', (0, 0), (-1, 0), colors.white),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 5),

                # ✅ Data Styling (white background)
                ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 9),
                ('ALIGN', (0, 1), (-1, -1), 'CENTER'),
                ('VALIGN', (0, 1), (-1, -1), 'MIDDLE'),
            ]))
            elements.append(table)

            # === Build PDF ===
            pdf.build(elements)

            # ✅ Success Message
            messagebox.showinfo("Success", f"Report generated successfully for {month} {year}.", parent=self.root)

            # ✅ Open the generated file automatically after success message
            if os.path.exists(file_path):
                os.startfile(file_path)  # Opens file using the default PDF viewer (Windows)

        except Exception as e:
            messagebox.showerror("Error", f"Error while generating report: {str(e)}", parent=self.root)

            
    def generate_report2(self):
        emp_id = self.repEmpid_var.get()

        if emp_id == "":
            messagebox.showerror("Error", "Please enter an Employee ID", parent=self.root)
            return

        try:
            conn = sqlite3.connect("system.db")
            cursor = conn.cursor()

            # Fetch salary details for the Employee ID
            query = "SELECT Reference_ID, Emp_ID, Emp_Name, Mobile, Original_Salary, Current_Salary, Month, Year FROM salarydetails WHERE Emp_ID = ?"
            cursor.execute(query, (emp_id,))
            records = cursor.fetchall()
            conn.close()

            if not records:
                messagebox.showinfo("No Data", f"No salary details found for Employee ID: {emp_id}", parent=self.root)
                return

            # === Create Folder in the Script Directory ===
            report_folder = os.path.join(os.getcwd(), 'SalaryReports')
            if not os.path.exists(report_folder):
                os.makedirs(report_folder)

            # ✅ Check if file already exists
            file_path = os.path.join(report_folder, f"Salary_Report_{emp_id}.pdf")

            if os.path.exists(file_path):
                counter = 1
                file_path = os.path.join(report_folder, f"D{counter}_Salary_Report_{emp_id}.pdf")
                while os.path.exists(file_path):
                    counter += 1
                    file_path = os.path.join(report_folder, f"D{counter}_Salary_Report_{emp_id}.pdf")

            # === Create PDF with A4 paper size ===
            pdf = SimpleDocTemplate(file_path, pagesize=A4)
            elements = []

            # === Title and Date/Time Section ===
            styles = getSampleStyleSheet()
            now = datetime.now()
            formatted_date = now.strftime("%d-%m-%Y")
            formatted_time = now.strftime("%I:%M:%S %p (%A)")

            # Company Heading
            heading = Paragraph("<b><font size=16>KUMAR CARS</font></b>", styles["Title"])
            elements.append(heading)
            elements.append(Spacer(1, 10))

            # Report Date and Time with Labels and Message
            date_label = Paragraph(f"<b>Date:</b> {formatted_date}", styles["Normal"])
            time_label = Paragraph(f"<b>Time:</b> {formatted_time}", styles["Normal"])
            generated_on = Paragraph(f"<i>(Report generated on {formatted_date} at {formatted_time})</i>", styles["Italic"])
            elements.append(date_label)
            elements.append(time_label)
            elements.append(generated_on)
            elements.append(Spacer(1, 20))

            # Report Title
            report_title = Paragraph(f"<b><font size=12>Salary Report for Employee ID: {emp_id}</font></b>", styles["Normal"])
            elements.append(report_title)
            elements.append(Spacer(1, 20))

            # === Table Data ===
            table_data = [['Ref ID', 'Emp ID', 'Emp Name', 'Mobile', 'Orig Salary', 'Curr Salary', 'Month', 'Year']]
            for row in records:
                table_data.append(list(row))

            # === Auto-adjust Column Widths Based on Content ===
            col_widths = [
                max(len(str(row[0])) for row in table_data) * 7,  # Reference ID
                max(len(str(row[1])) for row in table_data) * 7,  # Emp ID
                max(len(str(row[2])) for row in table_data) * 7,  # Emp Name
                max(len(str(row[3])) for row in table_data) * 7,  # Mobile
                60,  # Reduced Original Salary Width
                60,  # Reduced Current Salary Width
                max(len(str(row[6])) for row in table_data) * 7,  # Month
                max(len(str(row[7])) for row in table_data) * 7   # Year
            ]

            # === Create Table ===
            table = Table(table_data, colWidths=col_widths)
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.white),  # Set header background to white
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),   # Set header text to black
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 5),
                ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            elements.append(table)

            # === Build PDF ===
            pdf.build(elements)

            messagebox.showinfo("Success", f"Report Generated Successfully!\n\nFile saved at:\n{file_path}", parent=self.root)

            # ✅ Open the generated file instantly
            if os.path.exists(file_path):
                os.startfile(file_path)  # Opens file using the default PDF viewer (Windows)

        except Exception as e:
            messagebox.showerror("Error", f"Error while generating report: {str(e)}", parent=self.root)

    def on_close(self):
        if messagebox.askokcancel("Exit", "Do you really want to exit?",parent=self.root):
            self.root.destroy()

if __name__=="__main__":
    root=Tk()
    object=EmployeeSalarySection(root)
    root.mainloop()