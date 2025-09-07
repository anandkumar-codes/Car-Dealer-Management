from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import os
import time
from sellersection import SellerSection
from buyersection import BuyerSection
from expenses import ExpensesSection
from employees import EmployeeManagementSection
from salaries import EmployeeSalarySection
from deliverynote import DeliveryNote



class KumarCars:
    def __init__(self,root):
        self.root=root
        self.root.title("Kumar Cars | Dashboard")
        self.root.geometry("1366x700+0+0")
        self.root.config(bg="white")
        self.root.resizable(False,False)
        self.root.focus_force()
        self.root.grab_set()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        
        # Title
        mainTitle=Label(self.root,text="KUMAR CARS",font=("times new roman",45,"bold"),bg="#3B3D68",fg="white")
        mainTitle.place(x=0,y=0,relwidth=1)
        
        subTitle=Label(self.root,text="SALES, PURCHASE, FINANCE, INSURANCE & EXCHANGE",font=("times new roman",20,"bold"),bg="#145a32",fg="white")
        subTitle.place(x=0,y=75,relwidth=1)

        
        # img1
        image_path = os.path.join(os.path.dirname(__file__), "images/selling.jpg")
        try:
            self.img1 = Image.open(image_path).resize((500, 370), Image.Resampling.LANCZOS)
            self.img1 = ImageTk.PhotoImage(self.img1)
        except Exception as e:
            self.img1 = None  # Assign a default image or handle the error

        self.lbl_img1=Label(self.root,image=self.img1,bd=0,borderwidth=0,relief=RAISED,bg="white")
        self.lbl_img1.place(x=880,y=200)
        
        # img2
        image_path = os.path.join(os.path.dirname(__file__), "images/iseller.png")
        try:
            self.img2 = Image.open(image_path).resize((150, 150), Image.Resampling.LANCZOS)
            self.img2 = ImageTk.PhotoImage(self.img2)
        except Exception as e:
            self.img2 = None  # Assign a default image or handle the error

            
        # img3
        image_path = os.path.join(os.path.dirname(__file__), "images/ibuyer.png")
        try:
            self.img3 = Image.open(image_path).resize((150, 150), Image.Resampling.LANCZOS)
            self.img3 = ImageTk.PhotoImage(self.img3)
        except Exception as e:
            self.img3 = None  # Assign a default image or handle the error
        
            
        # img4
        image_path = os.path.join(os.path.dirname(__file__), "images/iexpense.png")
        try:
            self.img4 = Image.open(image_path).resize((150, 150), Image.Resampling.LANCZOS)
            self.img4 = ImageTk.PhotoImage(self.img4)
        except Exception as e:
            self.img4 = None  # Assign a default image or handle the error
            
        # img5
        image_path = os.path.join(os.path.dirname(__file__), "images/iemployee.png")
        try:
            self.img5 = Image.open(image_path).resize((150, 150), Image.Resampling.LANCZOS)
            self.img5 = ImageTk.PhotoImage(self.img5)
        except Exception as e:
            self.img5 = None  # Assign a default image or handle the error

        # img6
        image_path = os.path.join(os.path.dirname(__file__), "images/iempsal.png")
        try:
            self.img6 = Image.open(image_path).resize((150, 150), Image.Resampling.LANCZOS)
            self.img6 = ImageTk.PhotoImage(self.img6)
        except Exception as e:
            self.img6 = None  # Assign a default image or handle the error

            
        # img7
        image_path = os.path.join(os.path.dirname(__file__), "images/folder.png")
        try:
            self.img7 = Image.open(image_path).resize((150, 150), Image.Resampling.LANCZOS)
            self.img7 = ImageTk.PhotoImage(self.img7)
        except Exception as e:
            self.img7 = None  # Assign a default image or handle the error
            
            # img8
        image_path = os.path.join(os.path.dirname(__file__), "images/delivery.png")
        try:
            self.img8 = Image.open(image_path).resize((150, 150), Image.Resampling.LANCZOS)
            # self.img8 = Image.open(r"images/delivery.png").resize((150, 150), Image.Resampling.LANCZOS)
            self.img8 = ImageTk.PhotoImage(self.img8)
        except Exception as e:
            self.img8 = None  # Assign a default image or handle the error
        


        # ====================== Date and Time========================
        self.lbldateTime=Label(self.root,font=("times new roman",12,"bold"),fg="white",bg="#17202a")
        self.lbldateTime.place(x=0,y=115,relwidth=1)
        
        # =================== Buttons ==============
            
        sellerBtn=Button(self.root,text="Seller\nSection",image=self.img2,command=self.seller_section,font=("times new roman",15,"bold"),bd=0,cursor="hand2")
        sellerBtn.place(x=50,y=200,height=150,width=150)
        
        buyerBtn=Button(self.root,text="Buyer\nSection",image=self.img3,command=self.buyer_section,font=("times new roman",15,"bold"),bd=0,cursor="hand2")
        buyerBtn.place(x=250,y=200,height=150,width=150)
        
        expensesBtn=Button(self.root,text="Expenses",image=self.img4,command=self.expenses_section,font=("times new roman",15,"bold"),bd=0,cursor="hand2")
        expensesBtn.place(x=450,y=200,height=150,width=150)
        
        empBtn=Button(self.root,text="Employee\nManagement",image=self.img5,command=self.employee_section,font=("times new roman",15,"bold"),bd=0,cursor="hand2")
        empBtn.place(x=50,y=400,height=150,width=150)
        
        empSalaryBtn=Button(self.root,text="Employee\nSalaries",image=self.img6,command=self.salaries_section,font=("times new roman",15,"bold"),bd=0,cursor="hand2")
        empSalaryBtn.place(x=250,y=400,height=150,width=150)
        
        filesBtn=Button(self.root,text="Files\nFolder",image=self.img7,command=self.open_files,font=("times new roman",15,"bold"),bd=0,cursor="hand2")
        filesBtn.place(x=450,y=400,height=150,width=150)
        
        deliveryNoteBtn=Button(self.root,text="Delivery\nNote",image=self.img8,command=self.deivery_note,font=("times new roman",15,"bold"),bd=0,cursor="hand2")
        deliveryNoteBtn.place(x=650,y=200,height=150,width=150)
        
        self.logoutBtn=Button(self.root,text="Logout",command=self.logout,font=("times new roman",12,"bold"),bd=0,cursor="hand2",bg="#f34226",fg="white")
        self.logoutBtn.place(x=1150,y=160,height=30,width=150)
        
        # Bind hover events
        self.logoutBtn.bind("<Enter>", self.on_enter_logout)
        self.logoutBtn.bind("<Leave>", self.on_leave_logout)
                
        # =============================== Footer ===============================

        lblFooter = Label(self.root, text="© 2025 Kumar Cars. All Rights Reserved.", bg="#145A32", fg="white", font=("times new roman", 12),height=2)
        lblFooter.pack(side=BOTTOM, fill=X)


        self.datetime_update()
# ===================================== Functionality ======================================

    def datetime_update(self):
        date_=time.strftime("%d-%m-%Y (%A)")
        time_=time.strftime("%r")
        self.lbldateTime.config(text=f"Date: {str(date_)}\t\t\t\tTime: {str(time_)}")
        self.lbldateTime.after(200,self.datetime_update)
        
    def seller_section(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=SellerSection(self.new_win)
        
    def buyer_section(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=BuyerSection(self.new_win)
        
    def expenses_section(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=ExpensesSection(self.new_win)
        
    def employee_section(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=EmployeeManagementSection(self.new_win)
        
    def salaries_section(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=EmployeeSalarySection(self.new_win)
        
    def deivery_note(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=DeliveryNote(self.new_win)
        
    def open_files(self):
        try:
            root_dir = os.getcwd()
            allowed_folders = ["CarsList", "Expenses", "SalaryReports", "DeliveryNotes"]

            folders = [folder for folder in allowed_folders if os.path.isdir(os.path.join(root_dir, folder))]

            if not folders:
                print("No matching folders found in the root directory.")
                return

            # Create a new window to display folders
            self.folder_win = Toplevel(self.root)
            self.folder_win.title("📂 Available Folders")
            self.folder_win.geometry("400x400")
            self.folder_win.config(bg="white")
            self.folder_win.resizable(False, False)
            self.folder_win.grab_set()
            

            # Gradient Background
            canvas = Canvas(self.folder_win, width=400, height=400)
            canvas.pack(fill="both", expand=True)

            gradient = canvas.create_rectangle(0, 0, 400, 400, fill="", outline="")
            for i in range(400):
                color = f"#{255 - i//2:02x}{255 - i//4:02x}{255 - i//3:02x}"
                canvas.create_line(0, i, 400, i, fill=color)

            # Title
            Label(self.folder_win, text="Select a Folder", font=("Arial", 18, "bold"), bg="#ffffff", fg="#3B3D68").place(x=110, y=20)

            # Create rounded buttons with hover effects
            def on_enter(e, btn):
                btn.config(bg="#3B3D68", fg="white")

            def on_leave(e, btn):
                btn.config(bg="#f4f4f4", fg="black")

            y_pos = 80
            for folder in folders:
                folder_path = os.path.join(root_dir, folder)

                # FIX: Capture folder_path correctly using default argument in lambda
                btn = Button(
                    self.folder_win,
                    text=folder,
                    width=30,
                    height=2,
                    bg="#f4f4f4",
                    fg="black",
                    font=("Arial", 12, "bold"),
                    relief="flat",
                    bd=0,
                    command=lambda path=folder_path: self.open_folder(path)  # ✅ FIXED HERE
                )
                btn.place(x=50, y=y_pos)
                y_pos += 60

                # Add hover effect
                btn.bind("<Enter>", lambda e, b=btn: on_enter(e, b))
                btn.bind("<Leave>", lambda e, b=btn: on_leave(e, b))

            # Add soft shadow effect to the window
            self.folder_win.attributes('-topmost', True)
            self.folder_win.lift()

        except Exception as e:
            print(f"Error opening files: {e}")

    def open_folder(self, path):
        try:
            # Temporarily remove topmost attribute
            self.folder_win.attributes('-topmost', False)
            self.folder_win.withdraw()  # Hide the window temporarily

            os.startfile(path)  # ✅ Opens the folder in front

            # Restore window after opening folder
            self.folder_win.after(100, lambda: self.folder_win.deiconify()) 

        except Exception as e:
            print(f"Error opening folder {path}: {e}")
            
    # Hover effect functions for Logout button
    def on_enter_logout(self, event=""):
            self.logoutBtn.config(bg="#de2b2b", fg="white")

    def on_leave_logout(self, event=""):
            self.logoutBtn.config(bg="#f34226", fg="white")
    
    def on_close(self):
        if messagebox.askokcancel("Exit", "Do you really want to exit?",parent=self.root):
            self.root.destroy()
            os.system("python login.py")
    
    def logout(self):
        self.root.destroy()
        os.system("python login.py")

if __name__=="__main__":
    root=Tk()
    object=KumarCars(root)
    root.mainloop()