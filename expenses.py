from tkinter import *
from tkinter import ttk
from tkcalendar import DateEntry
from PIL import Image,ImageTk
from tkinter import messagebox
import sqlite3
import time
import os
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle,Paragraph, Spacer


class ExpensesSection:
    def __init__(self,root):
        self.root=root
        self.root.title("Kumar Cars | Expenses Section")
        self.root.geometry("1366x668+0+30")
        self.root.config(bg="white")
        self.root.resizable(False,False)
        self.root.focus_force()
        self.root.grab_set()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        
        
        # ================ Image ======================
        # img1
        image_path = os.path.join(os.path.dirname(__file__), "images/expense.jpg")
        try:
            self.img1 = Image.open(r"images/expense.jpg").resize((380, 380), Image.Resampling.LANCZOS)
            self.img1 = ImageTk.PhotoImage(self.img1)
        except Exception as e:
            self.img1 = None  # Assign a default image or handle the error
            print(f"Error loading image: {e}")

        self.lbl_img1=Label(self.root,image=self.img1,bd=0,borderwidth=0,relief=RAISED,bg="white")
        self.lbl_img1.place(x=980,y=250)
        
        
        # ====================== Main Title========================
        lblTitle=Label(self.root,text="EXPENSES MANAGEMENT",font=("verdana",20,"bold"),bg="#193f6a",fg="white")
        lblTitle.place(x=0,y=0,relwidth=1)
        
        # ====================== Date and Time========================
        self.lbldateTime=Label(self.root,text="time",font=("times new roman",12,"bold"),fg="white",bg="#ea6923")
        self.lbldateTime.place(x=0,y=40,relwidth=1)
        
        
        # ====================Labels And Entries ======================
        
        # eid
        self.expid_var=StringVar()
        lbleid=Label(self.root,text="*Expense ID",font=("Constantia",12,"bold"),bg="white",fg="#d11c10")
        lbleid.place(x=10,y=80)

        entryeid=Entry(self.root,textvariable=self.expid_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER,state="readonly")
        entryeid.place(x=110,y=80,width=150,height=20)
        
        # date
        lbldate=Label(self.root,text="Date",font=("Constantia",12,"bold"),bg="white")
        lbldate.place(x=270,y=80)

        self.entryDate=DateEntry(self.root,font=("times new roman",10,"bold"),relief=SOLID,foreground="white",justify=CENTER,date_pattern='dd-mm-yyyy')
        self.entryDate.place(x=320,y=80,width=100,height=20)
        
        # expon
        self.expon_var=StringVar()
        lblexpon=Label(self.root,text="Expense On",font=("Constantia",12,"bold"),bg="white")
        lblexpon.place(x=430,y=80)

        entryexpon=ttk.Combobox(self.root,textvariable=self.expon_var,font=("times new roman",10,"bold"),justify=CENTER,state="readonly")
        entryexpon['values']=("Select","Electricity","Rent","Water","Wifi","Showroom Bill","Paper Bill","Maintenance","Others")
        entryexpon.current(0)
        entryexpon.place(x=540,y=80,width=150,height=20)
        
        # amount
        self.amount_var=StringVar()
        lblamount=Label(self.root,text="Amount",font=("Constantia",12,"bold"),bg="white")
        lblamount.place(x=710,y=80)

        entryamount=Entry(self.root,textvariable=self.amount_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryamount.place(x=790,y=80,width=80,height=20)
        
        # description
        self.description_var=StringVar()
        lbldescription=Label(self.root,text="Description",font=("Constantia",12,"bold"),bg="white")
        lbldescription.place(x=880,y=80)

        entrydescription=Entry(self.root,textvariable=self.description_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entrydescription.place(x=990,y=80,width=300,height=20)
        
        # ============================ Buttons ========================
        
        # Add
        self.btnAdd=Button(self.root,command=self.add_expense,text="Add Expense",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#229954",fg="white")
        self.btnAdd.place(x=10,y=110,width=230,height=30)

        # Update
        self.btnUpdate=Button(self.root,command=self.update_expense,text="Update Expense",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#F5B041",state="disabled")
        self.btnUpdate.place(x=260,y=110,width=230,height=30)

        # Delete
        self.btnDelete=Button(self.root,command=self.delete_data,text="Delete Expense",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#F51B1B",fg="white",state="disabled")
        self.btnDelete.place(x=510,y=110,width=230,height=30)
       
        # Clear
        self.btnClear=Button(self.root,command=self.clear,text="Clear Fields",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#566573",fg="white")
        self.btnClear.place(x=760,y=110,width=230,height=30)
        
        # ===================== Treeview Table ========================

        treeFrame=Frame(self.root,relief=RIDGE,bd=2,bg="white")
        treeFrame.place(x=10,y=200,width=980,height=450)

        self.lblTitle=Label(treeFrame,text="ALL EXPENSES DETAILS",font=("verdana",10,"bold"),bg="#17a589",fg="white")
        self.lblTitle.pack(side=TOP,fill=X)


        scrollx=ttk.Scrollbar(treeFrame,orient=HORIZONTAL)
        scrolly=ttk.Scrollbar(treeFrame,orient=VERTICAL)

        self.expenseTable=ttk.Treeview(treeFrame,columns=("eid","date","eon","amount","des"),xscrollcommand=scrollx.set,yscrollcommand=scrolly.set)

        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)

        scrollx.config(command=self.expenseTable.xview)
        scrolly.config(command=self.expenseTable.yview)

        self.expenseTable.heading("eid",text="Expense ID")
        self.expenseTable.heading("date",text="Date")
        self.expenseTable.heading("eon",text="Expense On")
        self.expenseTable.heading("amount",text="Amount")
        self.expenseTable.heading("des",text="Description")
        

        self.expenseTable["show"]="headings"

        self.expenseTable.column("eid",width=100,anchor=CENTER)
        self.expenseTable.column("date",width=100,anchor=CENTER)
        self.expenseTable.column("eon",width=100,anchor=CENTER)
        self.expenseTable.column("amount",width=100,anchor=CENTER)
        self.expenseTable.column("des",width=200,anchor=CENTER)
    

        self.expenseTable.pack(fill=BOTH,expand=1)
        
        self.expenseTable.bind("<ButtonRelease-1>",self.get_cursor)
        
        # Search Frame
        # ====================== Search Frame =====================
        search_frame=Frame(self.root,relief=SOLID,bd=1,bg="white")
        search_frame.place(x=10,y=150,width=980,height=40)

        # Search By ExpenseID
        searchLabelExpenseID=Label(search_frame,text="Search By | Expense ID",font=("verdana",10,"bold"),bg="white")
        searchLabelExpenseID.place(x=5,y=8)

        self.var_search_ExpenseID=StringVar()
        entrySearchByExpenseID=Entry(search_frame,textvariable=self.var_search_ExpenseID,font=("verdana",10),bd=1,relief=SOLID,width=15)
        entrySearchByExpenseID.place(x=200,y=9)
        entrySearchByExpenseID.bind("<Key>",self.search_ExpID)

        #  Search By Date
        searchLabelDate=Label(search_frame,text="Date",font=("verdana",10,"bold"),bg="white")
        searchLabelDate.place(x=330,y=8)

        self.var_search_Date=StringVar()
        entrySearchByDate=Entry(search_frame,textvariable=self.var_search_Date,font=("verdana",10),bd=1,relief=SOLID,width=15)
        entrySearchByDate.place(x=390,y=9)
        entrySearchByDate.bind("<Key>",self.search_Date)

        #  Search By ExpenseOn
        searchLabelExpenseOn=Label(search_frame,text="Expense On",font=("verdana",10,"bold"),bg="white")
        searchLabelExpenseOn.place(x=520,y=8)

        self.var_search_ExpenseOn=StringVar()
        entrySearchByExpenseOn=Entry(search_frame,textvariable=self.var_search_ExpenseOn,font=("verdana",10),bd=1,relief=SOLID,width=15)
        entrySearchByExpenseOn.place(x=620,y=9)
        entrySearchByExpenseOn.bind("<Key>",self.search_ExpenseOn)
        
        # Show All
        btnClear=Button(search_frame,command=self.show_data,text="Show All",font=("verdana",8,"bold"),border=0,relief=RIDGE,bd=0,activebackground="#34495E",bg="#34495E",fg="white",cursor="hand2")
        btnClear.place(x=770,y=9,width=170,height=20)
        
        # ==================== Report Generation Section ==========================================
        reportFrame=LabelFrame(self.root,text="REPORT GENERATION SECTION",font=("verdana",10,"bold",UNDERLINE),bg="white",fg="black",relief=SOLID,bd=1)
        reportFrame.place(x=1000,y=110,width=350,height=150)
        
        lblRange=Label(reportFrame,text="Select the Dates To Generate The Report",font=("verdana",10,"bold"),bg="#1a5276",fg="white")
        lblRange.place(x=10,y=10)
        
        # From Date and To Date for Report Generation
        lbl_from = Label(reportFrame, text="From Date:", font=("Verdana", 10, "bold"), bg="white")
        lbl_from.place(x=0, y=50)
        
        self.entryfrom_date = DateEntry(reportFrame, font=("times new roman",9,"bold"), width=10, background="#17a589", foreground="white",relief=SOLID,bd=1,date_pattern="dd-mm-yyyy")
        self.entryfrom_date.place(x=90, y=50)

        lbl_to = Label(reportFrame, text="To Date:", font=("Verdana", 10, "bold"), bg="white")
        lbl_to.place(x=20, y=80)

        self.entryto_date = DateEntry(reportFrame, font=("times new roman",9,"bold"), width=10, background="#17a589", foreground="white",relief=SOLID,bd=1,date_pattern="dd-mm-yyyy")
        self.entryto_date.place(x=90, y=80)

        # Generate Report Button
        btn_generate_report = Button(reportFrame,command=self.generate_report,font=("times new roman",9,"bold") ,text="Generate Report",bg="#229954",fg="white",
                                      relief=SOLID, bd=1,cursor="hand2")
        btn_generate_report.place(x=180, y=65,height=20,width=150)

        
# ====================================================================================================
        self.datetime_update()
        self.ExpID()
        self.show_data()
# =============================== Functionality ======================================================

        
    def ExpID(self):
        a=str("EID")
        b=int(time.strftime("%I%M%S"))
        c=int(time.strftime("%d%m%Y"))
        d=str(a+str(b+c))
        self.expid_var.set(d)
        
    def datetime_update(self):
        date_=time.strftime("%d-%m-%Y (%A)")
        time_=time.strftime("%r")
        self.lbldateTime.config(text=f"Date: {str(date_)}\t\t\t\tTime: {str(time_)}")
        self.lbldateTime.after(200,self.datetime_update)
            
    # Show Data
    def show_data(self):
        con = sqlite3.connect(database=r'system.db')
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM expenses")
            data = cur.fetchall()
            if data:
                self.expenseTable.delete(*self.expenseTable.get_children())
                for row in data:
                    self.expenseTable.insert("", END, values=row)
                self.clear_search_fields()
        except Exception as es:
            messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)
        finally:
            cur.close()
            con.close()

    
    def get_cursor(self, event=""):
        try:
            row = self.expenseTable.focus()
            content = self.expenseTable.item(row)
            data = content.get("values", [])

            if len(data) >= 5:
                self.expid_var.set(data[0])
                self.entryDate.set_date(data[1])
                self.expon_var.set(data[2])
                self.amount_var.set(data[3])
                self.description_var.set(data[4])
                self.btnAdd.config(state="disabled")
                self.btnUpdate.config(state="normal")
                self.btnDelete.config(state="normal")
        except IndexError:
            pass

            
    # Add Data
    def add_expense(self):
        if self.expid_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Expense ID", parent=self.root)
        elif self.entryDate.get() == "":
            messagebox.showerror("Error", "Please Select the Date", parent=self.root)
        elif self.expon_var.get() == "Select":
            messagebox.showerror("Error", "Please Select the Type of Expense", parent=self.root)
        elif self.amount_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Amount", parent=self.root)
        elif not self.amount_var.get().isdigit():
            messagebox.showerror("Error", "Please enter a valid amount", parent=self.root)
        else:
            try:
                con = sqlite3.connect(database=r'system.db')
                cur = con.cursor()
                cur.execute("SELECT * FROM expenses WHERE Expense_ID=?", (self.expid_var.get(),))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showwarning("Error", "Expense ID Already Exists, Try Another Number", parent=self.root)
                else:
                    add = messagebox.askyesno("Add Expense", f"Are you sure to add Expense ID '{self.expid_var.get()}' to the list?", parent=self.root)
                    if add:
                        cur.execute("INSERT INTO expenses(Expense_ID, Date, Expense_On, Amount, Description) VALUES (?, ?, ?, ?, ?)", (
                            self.expid_var.get(),
                            self.entryDate.get(),
                            self.expon_var.get(),
                            self.amount_var.get(),
                            self.description_var.get() or ""
                        ))
                        con.commit()
                        self.show_data()
                        messagebox.showinfo("Success", f"Expense '{self.expid_var.get()}' Added Successfully", parent=self.root)
                        self.clear()
                con.close()
            except Exception as es:
                messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)

                
    # Update Data
    def update_expense(self):
        if self.expid_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Expense ID", parent=self.root)
        elif self.entryDate.get() == "":
            messagebox.showerror("Error", "Please Enter the Date", parent=self.root)
        elif self.expon_var.get() == "Select":
            messagebox.showerror("Error", "Please Select the Expense", parent=self.root)
        elif self.amount_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Amount", parent=self.root)
        elif not self.amount_var.get().isdigit():
            messagebox.showerror("Error", "Please enter a valid amount", parent=self.root)
        else:
            try:
                con = sqlite3.connect(database=r'system.db')
                cur = con.cursor()
                
                # Check if Expense ID exists
                cur.execute("SELECT * FROM expenses WHERE Expense_ID=?", (self.expid_var.get(),))
                row = cur.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Expense ID does not exist", parent=self.root)
                    con.close()
                    return
                
                update = messagebox.askyesno("Update", f"Are you sure to update information of '{self.expid_var.get()}'?", parent=self.root)
                if update:
                    cur.execute(
                        "UPDATE expenses SET Date=?, Expense_On=?, Amount=?, Description=? WHERE Expense_ID=?",
                        (
                            self.entryDate.get(),
                            self.expon_var.get(),
                            self.amount_var.get(),
                            self.description_var.get() or "",
                            self.expid_var.get()
                        )
                    )
                    con.commit()
                    self.show_data()
                    messagebox.showinfo("Updated", "Information Updated Successfully", parent=self.root)
                    self.clear()
                con.close()
            except Exception as es:
                messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)

    
    # Delete
    def delete_data(self):
        if not self.expid_var.get().strip():
            messagebox.showerror("Error", "Please Enter the Expense ID", parent=self.root)
            return
        
        try:
            with sqlite3.connect(database=r'system.db') as con:
                cur = con.cursor()
                cur.execute("SELECT * FROM expenses WHERE Expense_ID=?", (self.expid_var.get().strip(),))
                row = cur.fetchone()

                if row is None:
                    messagebox.showerror("Error", "Invalid Expense ID", parent=self.root)
                else:
                    confirm = messagebox.askyesno("Delete", f"Are you sure you want to delete Expense '{self.expid_var.get().strip()}'?", parent=self.root)
                    if confirm:
                        cur.execute("DELETE FROM expenses WHERE Expense_ID=?", (self.expid_var.get().strip(),))
                        self.show_data()
                        messagebox.showinfo("Deleted", f"Expense '{self.expid_var.get().strip()}' Deleted Successfully", parent=self.root)
                        self.clear()
        except Exception as es:
            messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)
                
    def clear(self):
        try:
            self.entryDate.set_date(datetime.today().date())  
            self.expon_var.set("Select")
            self.amount_var.set("")
            self.description_var.set("")
            self.ExpID()
            self.btnAdd.config(state="normal")
            self.btnUpdate.config(state="disabled")
            self.btnDelete.config(state="disabled")
            self.show_data()

            # Optional: Clear selection from Treeview
            self.expenseTable.selection_remove(self.expenseTable.selection())

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while clearing fields: {str(e)}", parent=self.root)
            
    def clear_search_fields(self):
        try:
            self.var_search_ExpenseID.set("")
            self.var_search_Date.set("")
            self.var_search_ExpenseOn.set("")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while clearing fields: {str(e)}", parent=self.root)
    
    # ====================== Search ========================
    # Search ExpID
    def search_ExpID(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from expenses where Expense_ID LIKE '%"+self.var_search_ExpenseID.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.expenseTable.delete(*self.expenseTable.get_children())
                for i in row:
                    self.expenseTable.insert("",END,values=i)
            else:
                self.expenseTable.delete(*self.expenseTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)
                
    # Search Date
    def search_Date(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from expenses where Date LIKE '%"+self.var_search_Date.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.expenseTable.delete(*self.expenseTable.get_children())
                for i in row:
                    self.expenseTable.insert("",END,values=i)
            else:
                self.expenseTable.delete(*self.expenseTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)
                
    # Search ExpenseON
    def search_ExpenseOn(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from expenses where Expense_On LIKE '%"+self.var_search_ExpenseOn.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.expenseTable.delete(*self.expenseTable.get_children())
                for i in row:
                    self.expenseTable.insert("",END,values=i)
            else:
                self.expenseTable.delete(*self.expenseTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)
                

    def generate_report(self):
        try:
            # Create Expenses folder in the root folder itself
            expenses_folder = os.path.join(os.getcwd(), 'Expenses')
            if not os.path.exists(expenses_folder):
                os.makedirs(expenses_folder)

            # Get date inputs in yyyy-mm-dd format for SQLite query
            from_date = self.entryfrom_date.get_date().strftime('%Y-%m-%d')
            to_date = self.entryto_date.get_date().strftime('%Y-%m-%d')

            # Convert from_date and to_date to dd-mm-yyyy format for display in title
            from_date_display = from_date[8:10] + '-' + from_date[5:7] + '-' + from_date[0:4]
            to_date_display = to_date[8:10] + '-' + to_date[5:7] + '-' + to_date[0:4]

            # Base filename without number
            base_filename = f'Expenses_Report_{from_date_display}_to_{to_date_display}.pdf'
            pdf_filename = os.path.join(expenses_folder, base_filename)

            # ➡️ If file exists, increment number in brackets before file name
            counter = 1
            while os.path.exists(pdf_filename):
                pdf_filename = os.path.join(expenses_folder, f'D({counter})_{base_filename}')
                counter += 1

            # Connect to database named 'system'
            conn = sqlite3.connect('system.db')
            cursor = conn.cursor()

            query = '''
                SELECT Expense_ID,
                    date(substr(Date, 7, 4) || '-' || substr(Date, 4, 2) || '-' || substr(Date, 1, 2)) AS Date,
                    Expense_On,
                    Amount,
                    Description
                FROM expenses
                WHERE date(substr(Date, 7, 4) || '-' || substr(Date, 4, 2) || '-' || substr(Date, 1, 2)) 
                BETWEEN date(?) AND date(?)
                ORDER BY Date ASC
            '''
            cursor.execute(query, (from_date, to_date))
            records = cursor.fetchall()

            # Calculate total amount
            total_amount = sum(record[3] for record in records)

            conn.close()

            if not records:
                messagebox.showinfo("No Data", "No records found for the selected date range.", parent=self.root)
                return

            # ➡️ Thin Margins
            left_margin = right_margin = top_margin = bottom_margin = 0.5 * inch
            pdf = SimpleDocTemplate(
                pdf_filename,
                pagesize=A4,
                leftMargin=left_margin,
                rightMargin=right_margin,
                topMargin=top_margin,
                bottomMargin=bottom_margin
            )
            elements = []

            # ➡️ Header Section
            styles = getSampleStyleSheet()

            # Kumar Cars Title
            company_title = Paragraph("<b>Kumar Cars</b>", styles['Title'])
            elements.append(company_title)

            # Report Title with converted date format
            report_title = Paragraph(f"<b>Expenses Report ({from_date_display} to {to_date_display})</b>", styles['Heading2'])
            elements.append(report_title)

            # Current date and time
            current_datetime = datetime.now().strftime('%d-%m-%Y %I:%M:%S (%A)')
            date_time = Paragraph(f"<i>Generated on: {current_datetime}</i>", styles['Normal'])
            elements.append(date_time)

            elements.append(Spacer(1, 12))

            # ➡️ Table Headers
            data = [['Expense ID', 'Date', 'Expense On', 'Amount', 'Description']]

            # ➡️ Format date to dd-mm-yyyy for PDF display
            for record in records:
                formatted_record = (
                    record[0],  # Expense ID
                    record[1][8:10] + '-' + record[1][5:7] + '-' + record[1][0:4],  # Convert yyyy-mm-dd to dd-mm-yyyy
                    record[2],  # Expense On
                    record[3],  # Amount
                    record[4]   # Description
                )
                data.append(formatted_record)

            # ➡️ Add total row at the end
            data.append(['', '', 'TOTAL', f'{total_amount}', ''])

            # ➡️ Define column widths for better alignment
            col_widths = [80, 80, 120, 80, 180]

            # ➡️ Create Table with Styling
            table = Table(data, colWidths=col_widths)

            # ➡️ Define table style
            style = TableStyle([
                # Header Styling (white background)
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
                ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 8),

                # Data Styling (white background)
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('ALIGN', (0, 1), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 10),
                ('ROWHEIGHT', (0, 0), (-1, -1), 20),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('WORDWRAP', (0, 0), (-1, -1)),

                # TOTAL Row Styling (light grey background, black text)
                ('BACKGROUND', (0, -1), (-1, -1), colors.lightgrey),
                ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
                ('TEXTCOLOR', (0, -1), (-1, -1), colors.black),
                ('ALIGN', (2, -1), (3, -1), 'CENTER'),
            ])
            table.setStyle(style)

            elements.append(table)

            # ➡️ Build the PDF
            pdf.build(elements)

            # ✅ Success message with dates instead of file path
            messagebox.showinfo("Success", f"Report generated successfully from {from_date_display} to {to_date_display}.", parent=self.root)

            # ✅ Open the generated file automatically after success message
            if os.path.exists(pdf_filename):
                os.startfile(pdf_filename)  # Windows only

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{e}", parent=self.root)

            
    def on_close(self):
        if messagebox.askokcancel("Exit", "Do you really want to exit?",parent=self.root):
            self.root.destroy()




                


if __name__=="__main__":
    root=Tk()
    object=ExpensesSection(root)
    root.mainloop()