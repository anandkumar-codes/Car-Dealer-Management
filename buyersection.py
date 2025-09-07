from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import sqlite3
from tkcalendar import DateEntry
from datetime import date
import os
from PIL import Image,ImageTk


class BuyerSection:
    def __init__(self, root):
        self.root = root
        self.root.title("Kumar Cars | Buyer Section")
        self.root.geometry("1366x668+0+20")
        self.root.config(bg="white")
        self.root.resizable(False, False)
        self.root.focus_force()
        self.root.grab_set()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        
        # ================ Image ======================
        # img1
        image_path = os.path.join(os.path.dirname(__file__), "images/buying.jpg")
        try:
            self.img1 = Image.open(r"images/buying.jpg").resize((380, 380), Image.Resampling.LANCZOS)
            self.img1 = ImageTk.PhotoImage(self.img1)
        except Exception as e:
            self.img1 = None  # Assign a default image or handle the error
            print(f"Error loading image: {e}")

        self.lbl_img1=Label(self.root,image=self.img1,bd=0,borderwidth=0,relief=RAISED,bg="white")
        self.lbl_img1.place(x=50,y=300)

        # ====================== Main Title ========================
        self.lblTitle = Label(self.root, text="KUMAR CARS", font=("times new roman", 30, "bold"), fg="white", bg="#1f847e")
        self.lblTitle.place(x=0, y=5, relwidth=1)

        # Heading
        lblHeading = Label(self.root, text="CAR BUYER SECTION", font=("verdana", 15, "bold"), bg="#469f41", fg="white")
        lblHeading.place(x=0, y=60, relwidth=1)

        # ============================= Vehicle No ================================
        self.vehicleno_var = StringVar()
        lblvehicleNo = Label(self.root, text="*Vehicle No", font=("Constantia", 12, "bold"), bg="white", fg="#145a32")
        lblvehicleNo.place(x=20, y=100)  

        self.entryvehicleNo = Entry(self.root, textvariable=self.vehicleno_var, font=("times new roman", 11, "bold"),
                                    relief=SOLID, bd=1, justify=CENTER)
        self.entryvehicleNo.place(x=120, y=100, width=180, height=22)

        self.btnFetch = Button(self.root, text="Fetch Details", font=("Constantia", 10, "bold"), relief=SOLID,
                               bd=1, cursor="hand2", bg="#229954", fg="white", command=self.fetch_details)
        self.btnFetch.place(x=320, y=100, width=100, height=22)

        # ============================= Seller Details ================================
        seller_frame = LabelFrame(self.root, text="Seller Details", font=("Constantia", 12, "bold",UNDERLINE), bg="#ebf5fb", relief=SOLID,bd=1)
        seller_frame.place(x=20, y=130, width=480, height=140)

        labels = ["Date", "Name", "Care Of", "ID Type", "ID Number", "Mobile", "Address"]
        self.seller_entries = {}

        x_pos = 10
        y_pos = 5
        for i, label in enumerate(labels):
            lbl = Label(seller_frame, text=label, font=("Constantia", 10,"bold"), bg="#ebf5fb", anchor="w")
            lbl.place(x=x_pos, y=y_pos, width=90)
            entry = Entry(seller_frame, font=("times new roman", 10,"bold"), relief=SOLID,justify=CENTER,state="readonly")
            entry.place(x=x_pos + 90, y=y_pos, width=120)
            self.seller_entries[label] = entry

            if (i + 1) % 2 == 0:
                y_pos += 28  # Reduced spacing between rows
                x_pos = 10
            else:
                x_pos += 220

        # ===================== Buyer Details ===============================
        buyer_frame = LabelFrame(self.root, text="Buyer Details", font=("Constantia", 12, "bold"), bg="#fcf3cf", relief=SOLID,bd=1)
        buyer_frame.place(x=520, y=100, width=830, height=220)
        
        # Date
        lblDate=Label(buyer_frame,text="Date",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblDate.place(x=10,y=10)

        self.entryDate=DateEntry(buyer_frame,font=("times new roman",11,"bold"),background="#318047",relief=SOLID,bd=1,fg="#f4d03f",justify=CENTER,date_pattern='dd-mm-yyyy')
        self.entryDate.place(x=60,y=10,width=100,height=20)
        
        # Buyer Name
        self.buyername_var=StringVar()
        lblbName=Label(buyer_frame,text="Buyer Name",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblbName.place(x=180,y=10)

        entrybName=Entry(buyer_frame,textvariable=self.buyername_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entrybName.place(x=290,y=10,width=220,height=20)
        
        # Buyer careof
        self.buyerco_var=StringVar()
        lblbcareof=Label(buyer_frame,text="C/o",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblbcareof.place(x=530,y=10)

        entrybcareof=Entry(buyer_frame,textvariable=self.buyerco_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entrybcareof.place(x=580,y=10,width=220,height=20)
        
        # idtype
        self.idtype_var=StringVar()
        lblidtype=Label(buyer_frame,text="ID Type",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblidtype.place(x=10,y=40)

        entryidtype=ttk.Combobox(buyer_frame,textvariable=self.idtype_var,font=("times new roman",10,"bold"),justify=CENTER,state="readonly")
        entryidtype["values"]=("Select", "Aadhar Card", "PAN Card","Driving License","Passport", "Voter ID", "Others")
        entryidtype.current(0)
        entryidtype.place(x=90,y=40,width=160,height=20)
        
        # idnum
        self.idnum_var=StringVar()
        lblidnum=Label(buyer_frame,text="ID Number",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblidnum.place(x=260,y=40)

        entryidnum=Entry(buyer_frame,textvariable=self.idnum_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryidnum.place(x=360,y=40,width=150,height=20)
        
        # mobile
        self.mobile_var=StringVar()
        lblmobile=Label(buyer_frame,text="Mobile",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblmobile.place(x=540,y=40)

        entrymobile=Entry(buyer_frame,textvariable=self.mobile_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entrymobile.place(x=620,y=40,width=180,height=20)
        
        # Address
        self.address_var=StringVar()
        lblAddress=Label(buyer_frame,text="Address",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblAddress.place(x=10,y=70)

        entryAddress=Entry(buyer_frame,textvariable=self.address_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryAddress.place(x=100,y=70,width=700,height=20)
        
        # amount
        self.amount_var=StringVar()
        lblamount=Label(buyer_frame,text="Amount",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblamount.place(x=10,y=100)

        entryamount=Entry(buyer_frame,textvariable=self.amount_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryamount.place(x=100,y=100,width=150,height=20)
        
        # advance
        self.advance_var=StringVar()
        lbladvance=Label(buyer_frame,text="Advance Amount",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lbladvance.place(x=280,y=100)

        entryadvance=Entry(buyer_frame,textvariable=self.advance_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryadvance.place(x=430,y=100,width=150,height=20)
        
        # balance
        self.balance_var=StringVar()
        lblbalance=Label(buyer_frame,text="Balance",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblbalance.place(x=600,y=100)

        entrybalance=Entry(buyer_frame,textvariable=self.balance_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entrybalance.place(x=680,y=100,width=120,height=20)
        
        lblReference = Label(buyer_frame, text="Reference Details", font=("Constantia", 12, "bold"), fg="white", bg="#1a5276", relief=SOLID,bd=1)
        lblReference.place(x=10, y=130)
        
        # Reference name
        self.refname_var=StringVar()
        lblRefName=Label(buyer_frame,text="Name",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblRefName.place(x=10,y=160)

        entryRefName=Entry(buyer_frame,textvariable=self.refname_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryRefName.place(x=70,y=160,width=120,height=20)
        
        # reference careof
        self.refcareof_var=StringVar()
        lblrefcareof=Label(buyer_frame,text="C/o",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblrefcareof.place(x=200,y=160)

        entryrefcareof=Entry(buyer_frame,textvariable=self.refcareof_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryrefcareof.place(x=240,y=160,width=120,height=20)
        
        # reference mobile
        self.refmobile_var=StringVar()
        lblrefmobile=Label(buyer_frame,text="Mobile",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblrefmobile.place(x=370,y=160)

        entryrefmobile=Entry(buyer_frame,textvariable=self.refmobile_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryrefmobile.place(x=440,y=160,width=120,height=20)
        
        # reference address
        self.refaddress_var=StringVar()
        lblrefaddress=Label(buyer_frame,text="Address",font=("Constantia",12,"bold"),bg="#fcf3cf")
        lblrefaddress.place(x=570,y=160)

        entryrefaddress=Entry(buyer_frame,textvariable=self.refaddress_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryrefaddress.place(x=640,y=160,width=160,height=20)
        
        # ============================ Buttons ========================
        
        # Add
        self.btnAdd=Button(self.root,command=self.add_buyer,text="Add Buyer",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#229954",fg="white")
        self.btnAdd.place(x=520,y=330,width=200,height=30)

        # Update
        self.btnUpdate=Button(self.root,command=self.update_buyer,text="Update Details",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#F5B041",state="disabled")
        self.btnUpdate.place(x=730,y=330,width=200,height=30)

        # Delete
        self.btnDelete=Button(self.root,command=self.delete_buyer,text="Delete Details",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#F51B1B",fg="white",state="disabled")
        self.btnDelete.place(x=940,y=330,width=200,height=30)
       
        # Clear
        self.btnClear=Button(self.root,command=self.clear,text="Clear Fields",font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#566573",fg="white")
        self.btnClear.place(x=1150,y=330,width=200,height=30)
        
        # Search Frame
        # ====================== Search Frame ====================

        # Search By Vehicle Number
        searchLabelVehicleNumber=Label(self.root,text="Search By | Vehicle Number",font=("verdana",10,"bold"),bg="white")
        searchLabelVehicleNumber.place(x=530,y=370)

        self.var_search_VehicleNumber=StringVar()
        entrySearchByVehicleNumber=Entry(self.root,textvariable=self.var_search_VehicleNumber,font=("verdana",10),bd=1,relief=SOLID,width=15,justify=CENTER)
        entrySearchByVehicleNumber.place(x=750,y=370)
        entrySearchByVehicleNumber.bind("<Key>",self.search_Vehicle_Number)

        
        # ===================== Treeview Table ========================

        treeFrame=Frame(self.root,relief=RIDGE,bd=2,bg="white")
        treeFrame.place(x=520,y=400,width=830,height=260)

        self.lblTitle=Label(treeFrame,text="ALL BUYER DETAILS",font=("verdana",10,"bold"),bg="#17a589",fg="white")
        self.lblTitle.pack(side=TOP,fill=X)


        scrollx=ttk.Scrollbar(treeFrame,orient=HORIZONTAL)
        scrolly=ttk.Scrollbar(treeFrame,orient=VERTICAL)

        self.buyerTable=ttk.Treeview(treeFrame,columns=("vn","date","name","careof","idtype","idnum","mobile","address","amount","advance","balance","refname","refcare","refmob","refadd"),xscrollcommand=scrollx.set,yscrollcommand=scrolly.set)

        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)

        scrollx.config(command=self.buyerTable.xview)
        scrolly.config(command=self.buyerTable.yview)

        self.buyerTable.heading("vn",text="Vehicle Number")
        self.buyerTable.heading("date",text="Date")
        self.buyerTable.heading("name",text="Buyer Name")
        self.buyerTable.heading("careof",text="C/o")
        self.buyerTable.heading("idtype",text="ID Type")
        self.buyerTable.heading("idnum",text="ID Number")
        self.buyerTable.heading("mobile",text="Mobile")
        self.buyerTable.heading("address",text="Address")
        self.buyerTable.heading("amount",text="Amount")
        self.buyerTable.heading("advance",text="Advance")
        self.buyerTable.heading("balance",text="Balance")
        self.buyerTable.heading("refname",text="Ref_Name")
        self.buyerTable.heading("refcare",text="Ref_C/o")
        self.buyerTable.heading("refmob",text="Ref_Mobile")
        self.buyerTable.heading("refadd",text="Ref_Address")
        
        
        

        self.buyerTable["show"]="headings"

        self.buyerTable.column("vn",width=100,anchor=CENTER)
        self.buyerTable.column("date",width=100,anchor=CENTER)
        self.buyerTable.column("name",width=100,anchor=CENTER)
        self.buyerTable.column("careof",width=100,anchor=CENTER)
        self.buyerTable.column("idtype",width=100,anchor=CENTER)
        self.buyerTable.column("idnum",width=100,anchor=CENTER)
        self.buyerTable.column("mobile",width=100,anchor=CENTER)
        self.buyerTable.column("address",width=100,anchor=CENTER)
        self.buyerTable.column("amount",width=100,anchor=CENTER)
        self.buyerTable.column("advance",width=100,anchor=CENTER)
        self.buyerTable.column("balance",width=100,anchor=CENTER)
        self.buyerTable.column("refname",width=100,anchor=CENTER)
        self.buyerTable.column("refcare",width=100,anchor=CENTER)
        self.buyerTable.column("refmob",width=100,anchor=CENTER)
        self.buyerTable.column("refadd",width=100,anchor=CENTER)
    

        self.buyerTable.pack(fill=BOTH,expand=1)
        
        self.buyerTable.bind("<ButtonRelease-1>",self.get_cursor)
        self.show_data()
        

    # ============================= Fetch Function ================================
    def fetch_details(self):
        vehicle_no = self.vehicleno_var.get()
        if not vehicle_no:
            messagebox.showerror("Error", "Vehicle No is required", parent=self.root)
            return

        try:
            con = sqlite3.connect("system.db")
            cur = con.cursor()

            # Check if vehicle is already sold (in buyer table)
            cur.execute("SELECT Buyer_Name FROM buyer WHERE Vehicle_Number=?", (vehicle_no,))
            buyer_row = cur.fetchone()
            if buyer_row:
                con.close()
                buyer_name = buyer_row[0]
                messagebox.showwarning("Information", f"The car with Vehicle Number '{vehicle_no}' has already been bought by {buyer_name}.",parent=self.root)
                return
            
            # Fetch seller details if not sold
            cur.execute("SELECT * FROM seller WHERE Vehicle_No=?", (vehicle_no,))
            row = cur.fetchone()
            con.close()

            if row:
                # Set Seller Details
                seller_values = row[1:8]
                for i, key in enumerate(self.seller_entries):
                    self.seller_entries[key].config(state="normal")  # Enable before inserting
                    self.seller_entries[key].delete(0, END)
                    self.seller_entries[key].insert(0, seller_values[i])
                    self.seller_entries[key].config(state="readonly")  # Set to readonly after inserting
                self.entryvehicleNo.config(state="readonly")
            else:
                messagebox.showerror("Error", "No record found", parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)

            
    # Show Data
    def show_data(self):
        con = sqlite3.connect(database=r'system.db')
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM buyer")
            data = cur.fetchall()
            if data:
                self.buyerTable.delete(*self.buyerTable.get_children())
                for row in data:
                    self.buyerTable.insert("", END, values=row)
        except Exception as es:
            messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)
        finally:
            cur.close()
            con.close()

                
    def get_cursor(self, event=""):
        row = self.buyerTable.focus()
        content = self.buyerTable.item(row)
        data = content.get("values")

        if data:
            try:
                (
                    self.vehicleno_var.set(data[0]),
                    self.entryDate.set_date(data[1]),
                    self.buyername_var.set(data[2]),
                    self.buyerco_var.set(data[3]),
                    self.idtype_var.set(data[4]),
                    self.idnum_var.set(data[5]),
                    self.mobile_var.set(data[6]),
                    self.address_var.set(data[7]),
                    self.amount_var.set(data[8]),
                    self.advance_var.set(data[9]),
                    self.balance_var.set(data[10]),
                    self.refname_var.set(data[11]),
                    self.refcareof_var.set(data[12]),
                    self.refmobile_var.set(data[13]),
                    self.refaddress_var.set(data[14])
                )

                # Update button states
                self.entryvehicleNo.config(state="readonly")
                self.btnAdd.config(state="disabled")
                self.btnUpdate.config(state="normal")
                self.btnDelete.config(state="normal")
                self.var_search_VehicleNumber.set("")

            except Exception as e:
                messagebox.showerror("Error", f"Error due to: {str(e)}", parent=self.root)

            
    # Add Data
    def add_buyer(self):
        if self.vehicleno_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Vehicle Number", parent=self.root)
        elif self.buyername_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Buyer Name", parent=self.root)
        elif self.idtype_var.get() == "Select":
            messagebox.showerror("Error", "Please Select the ID Type", parent=self.root)
        elif self.idnum_var.get() == "":
            messagebox.showerror("Error", "Please Enter the ID Number", parent=self.root)
        elif not (self.mobile_var.get().isdigit() and len(self.mobile_var.get()) == 10):
            messagebox.showerror("Error", "Please enter a valid Mobile Number of 10 digits", parent=self.root)
        else:
            try:
                con = sqlite3.connect(database=r'system.db')
                cur = con.cursor()
                cur.execute("SELECT * FROM buyer WHERE UPPER(Vehicle_Number)=?", (self.vehicleno_var.get().upper(),))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showwarning("Error", "Vehicle Already Sold to a Buyer", parent=self.root)
                else:
                    add = messagebox.askyesno(
                        "Add Vehicle",
                        f"Are you sure to add vehicle '{self.vehicleno_var.get()}' with buyer '{self.buyername_var.get()}' "
                        f"(Care of: {self.buyerco_var.get() or 'N/A'})?",
                        parent=self.root
                    )
                    if add:
                        cur.execute("INSERT INTO buyer(Vehicle_Number,Date,Buyer_Name,Care_of,ID_Type,ID_Number,Mobile,Address,Amount,Advance,Balance,RName,RCareOf,RMobile,RAddress) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                            self.vehicleno_var.get().upper(),
                            self.entryDate.get(),
                            self.buyername_var.get(),
                            self.buyerco_var.get() or "N/A",
                            self.idtype_var.get(),
                            self.idnum_var.get(),
                            self.mobile_var.get(),
                            self.address_var.get() or "N/A",
                            self.amount_var.get(),
                            self.advance_var.get(),
                            self.balance_var.get(),
                            self.refname_var.get(),
                            self.refcareof_var.get(),
                            self.refmobile_var.get(),
                            self.refaddress_var.get()
                        ))
                        con.commit()
                        self.show_data()
                        self.clear()
                        messagebox.showinfo("Success", f"Vehicle '{self.vehicleno_var.get()}' Added Successfully to Buyer '{self.buyername_var.get()}'", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)
            finally:
                if con:
                    con.close()

    # Update Data
    def update_buyer(self):
        if self.buyername_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Buyer Name", parent=self.root)
        elif self.idtype_var.get() == "Select":
            messagebox.showerror("Error", "Please Select the ID Type", parent=self.root)
        elif self.idnum_var.get() == "":
            messagebox.showerror("Error", "Please Enter the ID Number", parent=self.root)
        elif not (self.mobile_var.get().isdigit() and len(self.mobile_var.get()) == 10):
            messagebox.showerror("Error", "Please enter a valid Mobile Number of 10 digits", parent=self.root)   
        else:
            try:
                con = sqlite3.connect(database=r'system.db')
                cur = con.cursor()
                
                # Check if vehicle number exists
                cur.execute("SELECT * FROM buyer WHERE UPPER(Vehicle_Number)=?", (self.vehicleno_var.get().upper(),))
                row = cur.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Vehicle number not found! Please enter a valid vehicle number.", parent=self.root)
                    return

                update = messagebox.askyesno(
                    "Update",
                    f"Are you sure to update information of '{self.vehicleno_var.get()}'?",
                    parent=self.root
                )
                if update:
                    cur.execute(
                        "UPDATE buyer SET Date=?, Buyer_Name=?, Care_of=?, ID_Type=?, ID_Number=?, Mobile=?, Address=?, Amount=?, Advance=?, Balance=?, RName=?, RCareOf=?, RMobile=?, RAddress=?  WHERE UPPER(Vehicle_Number)=?",
                        (
                            self.entryDate.get(),
                            self.buyername_var.get(),
                            self.buyerco_var.get() or "N/A",
                            self.idtype_var.get(),
                            self.idnum_var.get(),
                            self.mobile_var.get(),
                            self.address_var.get() or "N/A",
                            self.amount_var.get(),
                            self.advance_var.get(),
                            self.balance_var.get(),
                            self.refname_var.get(),
                            self.refcareof_var.get(),
                            self.refmobile_var.get(),
                            self.refaddress_var.get(),
                            self.vehicleno_var.get().upper()
                        )
                    )
                    con.commit()
                    self.show_data()
                    messagebox.showinfo("Updated", "Information Updated Successfully", parent=self.root)
                    self.clear()
            except Exception as es:
                messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)
            finally:
                if con:
                    con.close()

    # Delete Data    
    def delete_buyer(self):
        if self.vehicleno_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Vehicle Number", parent=self.root)
            return
        
        try:
            con = sqlite3.connect(database=r'system.db')
            cur = con.cursor()

            # Check if vehicle number exists (case-insensitive)
            cur.execute("SELECT * FROM buyer WHERE UPPER(Vehicle_Number)=?", (self.vehicleno_var.get().upper(),))
            row = cur.fetchone()

            if row is None:
                messagebox.showerror("Error", "Invalid Vehicle Number! Please check and try again.", parent=self.root)
                return

            confirm = messagebox.askyesno(
                "Delete", 
                f"Are you sure you want to delete Vehicle '{self.vehicleno_var.get()}'?", 
                parent=self.root
            )
            if confirm:
                cur.execute("DELETE FROM buyer WHERE UPPER(Vehicle_Number)=?", (self.vehicleno_var.get().upper(),))
                con.commit()
                messagebox.showinfo("Deleted", f"Vehicle '{self.vehicleno_var.get()}' deleted successfully.", parent=self.root)
                self.show_data()
                self.clear()

        except Exception as es:
            messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)
        
        finally:
            if con:
                con.close()

            
    # ====================== Search ========================
    # Search Vehicle_Number
    def search_Vehicle_Number(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from buyer where Vehicle_Number LIKE '%"+self.var_search_VehicleNumber.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.buyerTable.delete(*self.buyerTable.get_children())
                for i in row:
                    self.buyerTable.insert("",END,values=i)
            else:
                self.buyerTable.delete(*self.buyerTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)

            
    from datetime import date

    def clear(self):
        self.vehicleno_var.set("")
        self.entryDate.set_date(date.today())  
        self.buyername_var.set("")
        self.buyerco_var.set("")
        self.idtype_var.set("Select")
        self.idnum_var.set("")
        self.mobile_var.set("")
        self.address_var.set("")
        self.amount_var.set("")
        self.advance_var.set("")
        self.balance_var.set("")
        self.refname_var.set("")
        self.refcareof_var.set("")
        self.refmobile_var.set("")
        self.refaddress_var.set("")
        # Reset state
        self.entryvehicleNo.config(state="normal")
        self.btnAdd.config(state="normal")
        self.btnUpdate.config(state="disabled")
        self.btnDelete.config(state="disabled")
        # Clear search box
        self.var_search_VehicleNumber.set("")
        # Clear table selection
        self.buyerTable.selection_remove(self.buyerTable.selection())
        self.buyerTable.focus("")  # Remove focus from any row
        self.show_data()

    
    def on_close(self):
        if messagebox.askokcancel("Exit", "Do you really want to exit?",parent=self.root):
            self.root.destroy()
                



if __name__ == "__main__":
    root = Tk()
    object = BuyerSection(root)
    root.mainloop()
