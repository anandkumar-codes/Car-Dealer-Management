from tkinter import *
from tkinter import messagebox
import sqlite3
import time
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
import os
from tkinter import messagebox
from datetime import datetime

class DeliveryNote:
    def __init__(self, root):
        self.root = root
        self.root.title("Kumar Cars | Delivery Note Cum Intermediation Receipt")
        self.root.geometry("1366x668+0+30")
        self.root.config(bg="white")
        self.root.resizable(False, False)
        self.root.focus_force()
        self.root.grab_set()

        # ====================== Main Title ========================
        self.lblTitle = Label(self.root, text="KUMAR CARS", font=("times new roman", 30, "bold"), fg="white", bg="#1f847e")
        self.lblTitle.place(x=0, y=5, relwidth=1)

        # Heading
        lblHeading = Label(self.root, text="DELIVERY NOTE CUM INTERMEDIATION RECEIPT", font=("verdana", 15, "bold"), bg="#469f41", fg="white")
        lblHeading.place(x=0, y=60, relwidth=1)
        
        # ====================== Date and Time ========================
        self.lbldateTime = Label(self.root, text="time", font=("times new roman", 12, "bold"), fg="white", bg="#ea6923")
        self.lbldateTime.place(x=0, y=100, relwidth=1)
        
        # ============================= Vehicle No ================================
        self.vehicleno_var = StringVar()
        lblvehicleNo = Label(self.root, text="*Vehicle No", font=("Constantia", 12, "bold"), bg="white", fg="#145a32")
        lblvehicleNo.place(x=430, y=140)  

        self.entryvehicleNo = Entry(self.root, textvariable=self.vehicleno_var, font=("times new roman", 11, "bold"),
                                    relief=SOLID, bd=1, justify=CENTER)
        self.entryvehicleNo.place(x=530, y=140, width=180, height=22)

        self.btnFetch = Button(self.root, text="Fetch Details", font=("Constantia", 10, "bold"), relief=SOLID,
                               bd=1, cursor="hand2", bg="#229954", fg="white", command=self.fetch_details)
        self.btnFetch.place(x=730, y=140, width=150, height=22)
        
        # ============================= Generate Button =============================
        btnGenerate = Button(root, text="Generate PDF", font=("Constantia", 10, "bold"), relief=SOLID,
                            bd=1, cursor="hand2", bg="#229954", fg="white", command=self.generate_pdf)
        btnGenerate.place(x=900, y=140, width=150, height=22)
        
        

        # =========================== Seller Details LabelFrame ==========================
        self.seller_details = {}
        self.seller_frame = LabelFrame(self.root, text="Seller Details", font=("times new roman", 12, "bold"),
                                       bg="white", fg="#145a32", bd=2, relief=RIDGE)
        self.seller_frame.place(x=5, y=200, width=670, height=400)

        seller_labels = [
            "Date", "Name", "Care Of", "ID Type", "ID Number", "Mobile", "Address", "Vehicle Name",
            "Model", "Mfg", "Fuel", "Chassis", "Engine", "CC", "Color", "Registration Date", "Valid Upto"
        ]
        
        x1, y1 = 10, 10
        for label in seller_labels:
            lbl = Label(self.seller_frame, text=label, font=("Constantia", 10, "bold"), bg="white", fg="#145a32")
            lbl.place(x=x1, y=y1)
            entry_var = StringVar()
            entry = Entry(self.seller_frame, textvariable=entry_var, font=("times new roman", 10, "bold"),
                          relief=SOLID, bd=1, justify=LEFT,state="readonly")
            entry.place(x=x1 + 150, y=y1, width=160)
            self.seller_details[label] = entry_var
            y1 += 30
            if y1 > 350:
                y1 = 10
                x1 += 320
        
        # =========================== Buyer Details LabelFrame ==========================
        self.buyer_details = {}
        self.buyer_frame = LabelFrame(self.root, text="Buyer Details", font=("times new roman", 12, "bold"),
                                      bg="white", fg="#145a32", bd=2, relief=RIDGE)
        self.buyer_frame.place(x=700, y=200, width=400, height=200)

        buyer_labels = ["Buyer Name", "Care of", "Mobile", "Address"]
        
        x2, y2 = 10, 10
        for label in buyer_labels:
            lbl = Label(self.buyer_frame, text=label, font=("Constantia", 10, "bold"), bg="white", fg="#145a32")
            lbl.place(x=x2, y=y2)
            entry_var = StringVar()
            entry = Entry(self.buyer_frame, textvariable=entry_var, font=("times new roman", 10, "bold"), state="readonly"
                          ,relief=SOLID, bd=1, justify=LEFT)
            entry.place(x=x2 + 150, y=y2, width=180)
            self.buyer_details[label] = entry_var
            y2 += 30

        self.datetime_update()

    # =============================== Fetch Details ================================
    def fetch_details(self):
        vehicle_no = self.vehicleno_var.get()
        if vehicle_no == "":
            messagebox.showerror("Error", "Please enter vehicle number",parent=self.root)
            self.clear_fields()
            return
        
        conn = sqlite3.connect('system.db')
        cursor = conn.cursor()

        # Fetch from seller table
        cursor.execute("SELECT Vehicle_No, Date, Name, Care_Of, ID_Type, ID_Number, Mobile, Address, Vehicle_Name, Model, Mfg, Fuel, Chassis, Engine, CC, Color, Registration_Date, Valid_Upto FROM seller WHERE Vehicle_No=?", (vehicle_no,))
        seller = cursor.fetchone()
        
        # Fetch from buyer table
        cursor.execute("SELECT Vehicle_Number, Buyer_Name, Care_of, Mobile, Address FROM buyer WHERE Vehicle_Number=?", (vehicle_no,))
        buyer = cursor.fetchone()
        
        conn.close()

        if not seller and not buyer:
            messagebox.showerror("Error", "Car details do not exist in both seller and buyer tables!",parent=self.root)
            self.clear_fields()
            return
        
        # Clear fields before updating
        self.clear_fields()

        # Handle missing seller details
        if not seller:
            messagebox.showwarning("Warning", "Car details do not exist in seller table!",parent=self.root)
        else:
            self.seller_details["Date"].set(seller[1] if seller[1] else "")
            self.seller_details["Name"].set(seller[2] if seller[2] else "")
            self.seller_details["Care Of"].set(seller[3] if seller[3] else "")
            self.seller_details["ID Type"].set(seller[4] if seller[4] else "")
            self.seller_details["ID Number"].set(seller[5] if seller[5] else "")
            self.seller_details["Mobile"].set(seller[6] if seller[6] else "")
            self.seller_details["Address"].set(seller[7] if seller[7] else "")
            self.seller_details["Vehicle Name"].set(seller[8] if seller[8] else "")
            self.seller_details["Model"].set(seller[9] if seller[9] else "")
            self.seller_details["Mfg"].set(seller[10] if seller[10] else "")
            self.seller_details["Fuel"].set(seller[11] if seller[11] else "")
            self.seller_details["Chassis"].set(seller[12] if seller[12] else "")
            self.seller_details["Engine"].set(seller[13] if seller[13] else "")
            self.seller_details["CC"].set(seller[14] if seller[14] else "")
            self.seller_details["Color"].set(seller[15] if seller[15] else "")
            self.seller_details["Registration Date"].set(seller[16] if seller[16] else "")
            self.seller_details["Valid Upto"].set(seller[17] if seller[17] else "")
            

        # Handle missing buyer details
        if not buyer:
            messagebox.showwarning("Warning", "Car details do not exist in buyer table!",parent=self.root)
        else:
            self.buyer_details["Buyer Name"].set(buyer[1] if buyer[1] else "")
            self.buyer_details["Care of"].set(buyer[2] if buyer[2] else "")
            self.buyer_details["Mobile"].set(buyer[3] if buyer[3] else "")
            self.buyer_details["Address"].set(buyer[4] if buyer[4] else "")


    # =============================== Clear Fields ================================
    def clear_fields(self):
        for key in self.seller_details:
            self.seller_details[key].set("")
        for key in self.buyer_details:
            self.buyer_details[key].set("")
    
    def clear_seller_fields(self):
        for key in self.seller_details:
            self.seller_details[key].set("")
    
    def clear_buyer_fields(self):
        for key in self.buyer_details:
            self.buyer_details[key].set("")

    # =============================== Update Date and Time ================================
    def datetime_update(self):
        date_ = time.strftime("%d-%m-%Y (%A)")
        time_ = time.strftime("%r")
        self.lbldateTime.config(text=f"Date: {str(date_)}\t\t\t\tTime: {str(time_)}")
        self.lbldateTime.after(200, self.datetime_update)
        
    def generate_pdf(self):
        vehicle_no = self.vehicleno_var.get()
        if not vehicle_no:
            messagebox.showerror("Error", "Please enter Vehicle Number",parent=self.root)
            return
        
        conn = sqlite3.connect('system.db')
        cursor = conn.cursor()

        # Fetch details from seller table
        cursor.execute("SELECT * FROM seller WHERE Vehicle_No=?", (vehicle_no,))
        seller_data = cursor.fetchone()

        # Fetch details from buyer table
        cursor.execute("SELECT * FROM buyer WHERE Vehicle_Number=?", (vehicle_no,))
        buyer_data = cursor.fetchone()

        conn.close()

        if not seller_data and not buyer_data:
            messagebox.showerror("Error", "Vehicle number does not exist in both seller and buyer tables.",parent=self.root)
            return
        elif not seller_data:
            messagebox.showerror("Error", "Vehicle details do not exist in Seller table.",parent=self.root)
            return
        elif not buyer_data:
            messagebox.showerror("Error", "Vehicle details do not exist in Buyer table.",parent=self.root)
            return

        # File path for saving PDF
        folder = "DeliveryNotes"
        if not os.path.exists(folder):
            os.makedirs(folder)
        file_path = os.path.join(folder, f"Delivery_Note_{vehicle_no}.pdf")

        # Create PDF canvas
        c = canvas.Canvas(file_path, pagesize=A4)
        width, height = A4

        # Title
        c.setFont("Helvetica-Bold", 14)
        c.drawString(125, height - 50, "DELIVERY NOTE CUM INTERMEDIATION RECEIPT")

        # Date and Time
        current_date = datetime.now().strftime('%d-%m-%Y')
        current_time = datetime.now().strftime('%I:%M %p (%A)')
        c.setFont("Helvetica", 10)
        c.drawString(40, height - 80, f"Date: {current_date}")
        c.drawString(320, height - 80, f"Time: {current_time}")

        # Buyer & Seller Details
        c.setFont("Helvetica", 10)
        c.drawString(40, height - 100, "I / We after satisfying myself / ourselves have taken delivery of Car / M. Cycle / Scooter")
        c.drawString(40, height - 115, f"Registered Owner: {seller_data[2]}")
        c.drawString(300, height - 115, f"C/o: {seller_data[3]}")
        c.drawString(40, height - 130, f"R/o: {seller_data[7]}")

        # ✅ Fetch from entry fields if they exist, otherwise use data from seller_data
        model = self.entry_model.get() if hasattr(self, 'entry_model') else (seller_data[9] if seller_data[9] else "")
        chassis_no = self.entry_chassis.get() if hasattr(self, 'entry_chassis') else (seller_data[15] if seller_data[15] else "")
        makers_name = self.entry_makers_name.get() if hasattr(self, 'entry_makers_name') else (seller_data[8] if seller_data[8] else "")
        engine_number = self.entry_engine.get() if hasattr(self, 'entry_engine') else (seller_data[16] if seller_data[16] else "")
        registration_date = self.entry_registration_date.get() if hasattr(self, 'entry_registration_date') else (seller_data[22] if seller_data[22] else "")
        color = self.entry_color.get() if hasattr(self, 'entry_color') else (seller_data[21] if seller_data[21] else "")

        # Vehicle Details
        c.drawString(40, height - 150, f"Bearing Registration No.: {seller_data[0]}")
        # c.drawString(320, height - 150, f"Class to Vehicle: {seller_data[8]}")
        c.drawString(40, height - 165, f"Model: {model}")
        c.drawString(320, height - 165, f"Chassis No.: {chassis_no}")
        c.drawString(40, height - 180, f"Maker’s Name: {makers_name}")
        c.drawString(320, height - 180, f"Engine Number: {engine_number}")
        c.drawString(40, height - 195, f"Date of Registration: {registration_date}")
        c.drawString(40, height - 210, f"Colour of Vehicle: {color}")

        # RC Transfer with Dashes
        c.drawString(40, height - 230, "Along with the R.C. Transfer letter/Temped Receipt ---------------------------------------------")

        # ✅ Draw NOTE beside the paragraph
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(colors.black)

        # Reduced box size and adjusted position to fit better
        c.rect(380, height - 305, 170, 40, stroke=1, fill=0)  # Box for NOTE
        c.drawString(450, height - 260, "NOTE:")

        # Reduced line spacing and moved text up
        c.setFont("Helvetica", 7)
        c.drawString(400, height - 280, "Please transfer the vehicle within 10 days")
        c.drawString(400, height - 290, "of purchase after which no claims will")
        c.drawString(400, height - 300, "be accepted.")

        # Responsibility Clause
        c.setFont("Helvetica-Bold", 9)
        c.drawString(40, height - 260, "Receipt for my personal conveyance only. The said Vehicle has been duly")
        c.drawString(40, height - 275, "approved by me and found to my entire satisfaction. I am from today onwards")
        c.drawString(40, height - 290, "responsible to pay all types of Traffic Offence Police Litigation accident")
        c.drawString(40, height - 305, "and R.T.O.'s Municipal (Including Octroi wheel) and Premium Insurance")
        c.drawString(40, height - 320, "of the said vehicle.")
        
        # Static "Through Dealers" and Other Labels
        c.setFont("Helvetica", 10)
        c.drawString(40, height - 340, "Through Dealers __________________________ Shop Name __________________________")
        c.drawString(40, height - 360, "Phone No. __________________________ T. Dealers Signature __________________________")

        # Seller and Buyer Address
        c.setFont("Helvetica-Bold", 10)
        c.drawString(40, height - 380, "(SELLER'S ADDRESS)")
        c.drawString(320, height - 380, "(PURCHASER'S ADDRESS)")

        c.setFont("Helvetica", 10)
        c.drawString(40, height - 400, f"Name: {seller_data[2]}")
        c.drawString(320, height - 400, f"Name: {buyer_data[2]}")
        c.drawString(40, height - 415, f"C/o: {seller_data[3]}")
        c.drawString(320, height - 415, f"C/o: {buyer_data[3]}")
        c.drawString(40, height - 430, f"Address: {seller_data[7]}")
        c.drawString(320, height - 430, f"Address: {buyer_data[7]}")
        c.drawString(40, height - 445, f"Ph: {seller_data[6]}")
        c.drawString(320, height - 445, f"Ph: {buyer_data[6]}")

        # Signatures
        c.setFont("Helvetica", 10)
        c.drawString(40, height - 550, "Seller's Signature: ___________________")
        c.drawString(320, height - 550, "Purchaser's Signature: ___________________")

        # Save PDF
        c.save()

        messagebox.showinfo("Success", f"PDF Generated Successfully!\nSaved at: {file_path}",parent=self.root)
        # ✅ Open the generated file instantly
        if os.path.exists(file_path):
            os.startfile(file_path)  # Opens file using the default PDF viewer on Windows


if __name__ == "__main__":
    root = Tk()
    obj = DeliveryNote(root)
    root.mainloop()
