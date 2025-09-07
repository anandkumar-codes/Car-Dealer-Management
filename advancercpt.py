from tkinter import *
from tkinter import messagebox
import sqlite3
import time
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from datetime import datetime

class AdvanceReceipt:
    def __init__(self, root):
        self.root = root
        self.root.title("Kumar Cars | Advance Receipt")
        self.root.geometry("1366x668+0+30")
        self.root.config(bg="white")
        self.root.resizable(False, False)
        self.root.focus_force()
        self.root.grab_set()
        
        # ====================== Main Title ========================
        lblTitle = Label(self.root, text="ADVANCE RECEIPT", font=("verdana", 20, "bold"), bg="GREEN", fg="white")
        lblTitle.place(x=0, y=0, relwidth=1)
        
        # ====================== Date and Time =====================
        self.lbldateTime = Label(self.root, text="time", font=("times new roman", 12, "bold"), fg="white", bg="#1a5276")
        self.lbldateTime.place(x=0, y=40, relwidth=1)
        
        # ====================== Date and Time Fields =====================
        Label(self.root, text="Date:", font=("times new roman", 12, "bold"), bg="white").place(x=10, y=100)
        self.entryDate = Entry(self.root, font=("times new roman", 10), relief=SOLID, bd=1)
        self.entryDate.place(x=60, y=100, width=120)

        Label(self.root, text="Time:", font=("times new roman", 12, "bold"), bg="white").place(x=200, y=100)
        self.entryTime = Entry(self.root, font=("times new roman", 10), relief=SOLID, bd=1)
        self.entryTime.place(x=250, y=100, width=120)
                
        # ============================= Vehicle No ================================
        self.vehicleno_var = StringVar()
        lblvehicleNo = Label(self.root, text="*Vehicle No", font=("Constantia", 12, "bold"), bg="white", fg="#145a32")
        lblvehicleNo.place(x=450, y=90)

        self.entryvehicleNo = Entry(self.root, textvariable=self.vehicleno_var, font=("times new roman", 11, "bold"),
                                    relief=SOLID, bd=1, justify=CENTER)
        self.entryvehicleNo.place(x=550, y=90, width=180, height=22)

        self.btnFetch = Button(self.root, text="Fetch Details", font=("Constantia", 10, "bold"), relief=SOLID,
                               bd=1, cursor="hand2", bg="#229954", fg="white", command=self.fetch_details)
        self.btnFetch.place(x=750, y=90, width=150, height=22)
        
        # ===================== Seller Details ====================
        Label(self.root, text="Owner Details", font=("Constantia", 12, "bold"), bg="white", fg="red").place(x=100, y=140)

        self.seller_name = StringVar()
        Label(self.root, text="Name:", font=("times new roman", 12), bg="white").place(x=100, y=170)
        Entry(self.root, textvariable=self.seller_name, font=("times new roman", 12), relief=SOLID, bd=1).place(x=200, y=170, width=200)

        self.seller_care_of = StringVar()
        Label(self.root, text="Care Of:", font=("times new roman", 12), bg="white").place(x=450, y=170)
        Entry(self.root, textvariable=self.seller_care_of, font=("times new roman", 12), relief=SOLID, bd=1).place(x=550, y=170, width=200)

        self.seller_mobile = StringVar()
        Label(self.root, text="Mobile:", font=("times new roman", 12), bg="white").place(x=100, y=200)
        Entry(self.root, textvariable=self.seller_mobile, font=("times new roman", 12), relief=SOLID, bd=1).place(x=200, y=200, width=200)

        self.seller_address = StringVar()
        Label(self.root, text="Address:", font=("times new roman", 12), bg="white").place(x=450, y=200)
        Entry(self.root, textvariable=self.seller_address, font=("times new roman", 12), relief=SOLID, bd=1).place(x=550, y=200, width=200)

        self.seller_vehicle_name = StringVar()
        Label(self.root, text="Vehicle Name:", font=("times new roman", 12), bg="white").place(x=100, y=230)
        Entry(self.root, textvariable=self.seller_vehicle_name, font=("times new roman", 12), relief=SOLID, bd=1).place(x=200, y=230, width=200)

        self.seller_model = StringVar()
        Label(self.root, text="Model:", font=("times new roman", 12), bg="white").place(x=450, y=230)
        Entry(self.root, textvariable=self.seller_model, font=("times new roman", 12), relief=SOLID, bd=1).place(x=550, y=230, width=200)

        self.seller_chassis = StringVar()
        Label(self.root, text="Chassis:", font=("times new roman", 12), bg="white").place(x=100, y=260)
        Entry(self.root, textvariable=self.seller_chassis, font=("times new roman", 12), relief=SOLID, bd=1).place(x=200, y=260, width=200)

        self.seller_engine = StringVar()
        Label(self.root, text="Engine:", font=("times new roman", 12), bg="white").place(x=450, y=260)
        Entry(self.root, textvariable=self.seller_engine, font=("times new roman", 12), relief=SOLID, bd=1).place(x=550, y=260, width=200)
        
        # ===================== Buyer Details ====================
        Label(self.root, text="Buyer Details", font=("Constantia", 12, "bold"), bg="white", fg="red").place(x=100, y=300)

        self.buyer_name = StringVar()
        Label(self.root, text="Name:", font=("times new roman", 12), bg="white").place(x=100, y=330)
        Entry(self.root, textvariable=self.buyer_name, font=("times new roman", 12), relief=SOLID, bd=1).place(x=200, y=330, width=200)

        self.buyer_care_of = StringVar()
        Label(self.root, text="Care Of:", font=("times new roman", 12), bg="white").place(x=450, y=330)
        Entry(self.root, textvariable=self.buyer_care_of, font=("times new roman", 12), relief=SOLID, bd=1).place(x=550, y=330, width=200)

        self.buyer_mobile = StringVar()
        Label(self.root, text="Mobile:", font=("times new roman", 12), bg="white").place(x=100, y=360)
        Entry(self.root, textvariable=self.buyer_mobile, font=("times new roman", 12), relief=SOLID, bd=1).place(x=200, y=360, width=200)

        self.buyer_address = StringVar()
        Label(self.root, text="Address:", font=("times new roman", 12), bg="white").place(x=450, y=360)
        Entry(self.root, textvariable=self.buyer_address, font=("times new roman", 12), relief=SOLID, bd=1).place(x=550, y=360, width=200)

        self.buyer_amount = StringVar()
        Label(self.root, text="Amount:", font=("times new roman", 12), bg="white").place(x=100, y=390)
        Entry(self.root, textvariable=self.buyer_amount, font=("times new roman", 12), relief=SOLID, bd=1).place(x=200, y=390, width=200)

        self.buyer_advance = StringVar()
        Label(self.root, text="Advance:", font=("times new roman", 12), bg="white").place(x=450, y=390)
        Entry(self.root, textvariable=self.buyer_advance, font=("times new roman", 12), relief=SOLID, bd=1).place(x=550, y=390, width=200)

        self.buyer_balance = StringVar()
        Label(self.root, text="Balance:", font=("times new roman", 12), bg="white").place(x=100, y=420)
        Entry(self.root, textvariable=self.buyer_balance, font=("times new roman", 12), relief=SOLID, bd=1).place(x=200, y=420, width=200)
        
        # # ===================== Seller Details ====================
        Label(self.root, text="Seller Details", font=("Constantia", 12, "bold"), bg="white", fg="red").place(x=100, y=450)

        self.sel_name_var=StringVar()
        Label(self.root, text="Name:", font=("times new roman", 12), bg="white").place(x=100, y=480)
        Entry(self.root, textvariable=self.sel_name_var, font=("times new roman", 12), relief=SOLID, bd=1).place(x=200, y=480, width=200)
        
        self.sel_car_var=StringVar()
        Label(self.root, text="Care Of:", font=("times new roman", 12), bg="white").place(x=450, y=480)
        Entry(self.root, textvariable=self.sel_car_var,font=("times new roman", 12), relief=SOLID, bd=1).place(x=550, y=480, width=200)
        
        self.sel_add_var=StringVar()
        Label(self.root, text="Address", font=("times new roman", 12), bg="white").place(x=100, y=510)
        Entry(self.root, textvariable=self.sel_add_var, font=("times new roman", 12), relief=SOLID, bd=1).place(x=200, y=510, width=200)
        
        self.sel_mob_var=StringVar()
        Label(self.root, text="Mobile:", font=("times new roman", 12), bg="white").place(x=450, y=510)
        Entry(self.root, textvariable=self.sel_mob_var,font=("times new roman", 12), relief=SOLID, bd=1).place(x=550, y=510, width=200)
        
        # Generate Button
        
        self.btnGenerate = Button(self.root, text="Generate Receipt", font=("Constantia", 10, "bold"), relief=SOLID,
                               bd=1, cursor="hand2", bg="#229954", fg="white")
        self.btnGenerate.place(x=1000, y=90, width=150, height=22)


        self.set_datetime()
    # ====================== Function to Set Date and Time =====================
    def set_datetime(self):
        current_time = time.strftime('%I:%M:%S %p')  # 12-hour format
        current_date = time.strftime('%d-%m-%Y (%A)')
        self.entryDate.delete(0, END)
        self.entryTime.delete(0, END)
        self.entryDate.insert(0, current_date)
        self.entryTime.insert(0, current_time)
        # self.root.after(1000, self.et_datetime)  # Update every second
        
    def fetch_details(self):
            vehicle_no = self.vehicleno_var.get()
            if vehicle_no == "":
                messagebox.showerror("Error", "Vehicle number is required", parent=self.root)
                return
            
            con = sqlite3.connect("system.db")
            cur = con.cursor()
            
            # Fetch seller details
            cur.execute("SELECT Vehicle_No, Name, Care_Of, Mobile, Address, Vehicle_Name, Model, Chassis, Engine FROM seller WHERE Vehicle_No = ?", (vehicle_no,))
            seller = cur.fetchone()
            
            # Fetch buyer details
            cur.execute("SELECT Buyer_Name, Care_Of, Mobile, Address, Amount, Advance, Balance FROM buyer WHERE Vehicle_Number = ?", (vehicle_no,))
            buyer = cur.fetchone()
            
            if seller:  
                self.seller_name.set(seller[1])
                self.seller_care_of.set(seller[2])
                self.seller_mobile.set(seller[3])
                self.seller_address.set(seller[4])
                self.seller_vehicle_name.set(seller[5])
                self.seller_model.set(seller[6])
                self.seller_chassis.set(seller[7])
                self.seller_engine.set(seller[8])
            else:
                messagebox.showwarning("Not Found", "Vehicle details not found in seller table")

            if buyer:
                self.buyer_name.set(buyer[0])
                self.buyer_care_of.set(buyer[1])
                self.buyer_mobile.set(buyer[2])
                self.buyer_address.set(buyer[3])
                self.buyer_amount.set(buyer[4])
                self.buyer_advance.set(buyer[5])
                self.buyer_balance.set(buyer[6])
            else:
                messagebox.showwarning("Not Found", "Vehicle details not found in buyer table")
            
            con.close()
            
            



if __name__ == "__main__":
    root = Tk()
    obj = AdvanceReceipt(root)
    root.mainloop()
