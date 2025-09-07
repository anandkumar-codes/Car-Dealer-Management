from tkinter import *
from tkinter import ttk
from tkcalendar import DateEntry
from tkinter import messagebox
import sqlite3
import time
import os
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

class SellerSection:
    def __init__(self,root):
        self.root=root
        self.root.title("Kumar Cars | Seller Section")
        self.root.geometry("1366x668+0+30")
        self.root.config(bg="white")
        self.root.resizable(False,False)
        self.root.focus_force()
        self.root.grab_set()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        
        # ====================== Main Title========================
        self.lblTitle=Label(self.root,text="KUMAR CARS",font=("times new roman",30,"bold"),fg="white",bg="#239b56")
        self.lblTitle.place(x=0,y=5,relwidth=1)
        
        # ====================== Date and Time========================
        self.lbldateTime=Label(self.root,font=("times new roman",12,"bold"),fg="white",bg="#1a5276")
        self.lbldateTime.place(x=0,y=60,relwidth=1)
        
        # Heading
        lblHeading=Label(self.root,text="CAR SELLER SECTION",font=("verdana",15,"bold"),bg="#e67a3c",fg="white")
        lblHeading.place(x=0,y=90,relwidth=1)
        
        # ============== Date and Vehicle Number ===================
        # Date
        lblDate=Label(self.root,text="Date",font=("Constantia",12,"bold"),bg="white")
        lblDate.place(x=350,y=125)

        self.entryDate=DateEntry(self.root,font=("times new roman",11,"bold"),background="#318047",relief=SOLID,bd=1,fg="#f4d03f",justify=CENTER,date_pattern='dd-mm-yyyy')
        self.entryDate.place(x=400,y=125,width=100,height=20)
        
        # Vehicle No
        self.vehicleno_var=StringVar()
        lblvehicleNo=Label(self.root,text="*Vehicle No",font=("Constantia",12,"bold"),bg="white",fg="#7b241c")
        lblvehicleNo.place(x=520,y=125)

        self.entryvehicleNo=Entry(self.root,textvariable=self.vehicleno_var,font=("times new roman",11,"bold"),bg="#ffe4b9",relief=SOLID,bd=1,justify=CENTER)
        self.entryvehicleNo.place(x=620,y=125,width=200,height=20)
    
        # ===================== Customer Details Frame ===========================
        customerFrame=LabelFrame(self.root,text="SELLER DETAILS",font=("times new roman",10,"bold",UNDERLINE),fg="black",bg="#d9fce3",relief=SOLID,bd=1)
        customerFrame.place(x=10,y=150,width=500,height=120)
        
        # Name
        self.name_var=StringVar()
        lblName=Label(customerFrame,text="Name",font=("Constantia",12,"bold"),bg="#d9fce3")
        lblName.place(x=10,y=10)

        entryName=Entry(customerFrame,textvariable=self.name_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryName.place(x=70,y=10,width=180,height=20)
        
        # careof
        self.careof_var=StringVar()
        lblcareof=Label(customerFrame,text="C/o",font=("Constantia",12,"bold"),bg="#d9fce3")
        lblcareof.place(x=260,y=10)

        entrycareof=Entry(customerFrame,textvariable=self.careof_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entrycareof.place(x=300,y=10,width=190,height=20)
        
        # idtype
        self.idtype_var=StringVar()
        lblidtype=Label(customerFrame,text="ID Type",font=("Constantia",12,"bold"),bg="#d9fce3")
        lblidtype.place(x=10,y=40)

        entryidtype=ttk.Combobox(customerFrame,textvariable=self.idtype_var,font=("times new roman",10,"bold"),justify=CENTER,state="readonly")
        entryidtype["values"]=("Select", "Aadhar Card", "PAN Card","Driving License","Passport", "Voter ID", "Others")
        entryidtype.current(0)
        entryidtype.place(x=90,y=40,width=160,height=20)
        
        # idnum
        self.idnum_var=StringVar()
        lblidnum=Label(customerFrame,text="ID Number",font=("Constantia",12,"bold"),bg="#d9fce3")
        lblidnum.place(x=260,y=40)

        entryidnum=Entry(customerFrame,textvariable=self.idnum_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryidnum.place(x=360,y=40,width=130,height=20)
        
        # mobile
        self.mobile_var=StringVar()
        lblmobile=Label(customerFrame,text="Mobile",font=("Constantia",12,"bold"),bg="#d9fce3")
        lblmobile.place(x=10,y=70)

        entrymobile=Entry(customerFrame,textvariable=self.mobile_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entrymobile.place(x=90,y=70,width=130,height=20)
        
        # Address
        self.address_var=StringVar()
        lblAddress=Label(customerFrame,text="Address",font=("Constantia",12,"bold"),bg="#d9fce3")
        lblAddress.place(x=230,y=70)

        entryAddress=Entry(customerFrame,textvariable=self.address_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryAddress.place(x=300,y=70,width=190,height=20)
        
        # ===================== Vehicle Details Frame ===========================
        vehicleFrame=LabelFrame(self.root,text="VEHICLE DETAILS",font=("times new roman",10,"bold",UNDERLINE),fg="black",bg="#feecfd",relief=SOLID,bd=1)
        vehicleFrame.place(x=520,y=150,width=500,height=120)
        
        # vehiclename
        self.vehiclename_var=StringVar()
        lblvehiclename=Label(vehicleFrame,text="Vehicle Name",font=("Constantia",12,"bold"),bg="#feecfd")
        lblvehiclename.place(x=10,y=10)

        entryvehiclename=Entry(vehicleFrame,textvariable=self.vehiclename_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryvehiclename.place(x=130,y=10,width=170,height=20)
        
        # model
        self.model_var=StringVar()
        lblmodel=Label(vehicleFrame,text="Model",font=("Constantia",12,"bold"),bg="#feecfd")
        lblmodel.place(x=310,y=10)

        entrymodel=Entry(vehicleFrame,textvariable=self.model_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entrymodel.place(x=380,y=10,width=110,height=20)
        
        # monthofmfg
        lblmonthofmfg=Label(vehicleFrame,text="Mnth Yr Of Mfg",font=("Constantia",12,"bold"),bg="#feecfd")
        lblmonthofmfg.place(x=10,y=40)

        self.entrymonthofmfg=DateEntry(vehicleFrame,font=("times new roman",11,"bold"),relief=SOLID,bd=1,background="#17a589",fg="#100D4D",justify=CENTER,date_pattern="dd-mm-yyyy")
        self.entrymonthofmfg.place(x=140,y=40,width=110,height=20)
        
        # fuelused
        self.fuel_var=StringVar()
        lblfuelused=Label(vehicleFrame,text="Fuel Used",font=("Constantia",12,"bold"),bg="#feecfd")
        lblfuelused.place(x=290,y=40)

        entryfuelused=ttk.Combobox(vehicleFrame,textvariable=self.fuel_var,font=("times new roman",10,"bold"),justify=CENTER,state="readonly")
        entryfuelused['values']=("Select","Petrol","Diesel","Electric","Hybrid","CNG","Others")
        entryfuelused.current(0)
        entryfuelused.place(x=380,y=40,width=110,height=20)
        
        # finance
        self.finance_var=StringVar()
        lblfinance=Label(vehicleFrame,text="Finance Dt",font=("Constantia",12,"bold"),bg="#feecfd")
        lblfinance.place(x=10,y=70)

        entryfinance=Entry(vehicleFrame,textvariable=self.finance_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryfinance.place(x=110,y=70,width=100,height=20)
        
        # famount
        self.famount_var=StringVar()
        lblfamount=Label(vehicleFrame,text="Amount",font=("Constantia",12,"bold"),bg="#feecfd")
        lblfamount.place(x=220,y=70)

        entryfamount=Entry(vehicleFrame,textvariable=self.famount_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryfamount.place(x=300,y=70,width=70,height=20)
        
        # fbalance
        self.fbalance_var=StringVar()
        lblfbalance=Label(vehicleFrame,text="Bal",font=("Constantia",12,"bold"),bg="#feecfd")
        lblfbalance.place(x=380,y=70)

        entryfbalance=Entry(vehicleFrame,textvariable=self.fbalance_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryfbalance.place(x=420,y=70,width=70,height=20)
        
        # ===================== RC Details Frame ===========================
        rcFrame=LabelFrame(self.root,text="RC DETAILS",font=("times new roman",10,"bold",UNDERLINE),fg="black",bg="#eefbce",relief=SOLID,bd=1)
        rcFrame.place(x=10,y=270,width=1010,height=120)
        
        # chassis
        self.chassis_var=StringVar()
        lblchassis=Label(rcFrame,text="Chassis Number",font=("Constantia",12,"bold"),bg="#eefbce")
        lblchassis.place(x=10,y=10)

        entrychassis=Entry(rcFrame,textvariable=self.chassis_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entrychassis.place(x=150,y=10,width=170,height=20)
        
        # engine
        self.engine_var=StringVar()
        lblengine=Label(rcFrame,text="Engine Number",font=("Constantia",12,"bold"),bg="#eefbce")
        lblengine.place(x=330,y=10)

        entryengine=Entry(rcFrame,textvariable=self.engine_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryengine.place(x=470,y=10,width=170,height=20)
        
        # cubuic
        self.cubuic_var=StringVar()
        lblcubuic=Label(rcFrame,text="Cubuic Capacity(CC)",font=("Constantia",12,"bold"),bg="#eefbce")
        lblcubuic.place(x=650,y=10)

        entrycubuic=Entry(rcFrame,textvariable=self.cubuic_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entrycubuic.place(x=820,y=10,width=180,height=20)
        
        # wheel
        self.wheel_var=StringVar()
        lblwheel=Label(rcFrame,text="Wheel Base",font=("Constantia",12,"bold"),bg="#eefbce")
        lblwheel.place(x=10,y=40)

        entrywheel=Entry(rcFrame,textvariable=self.wheel_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entrywheel.place(x=150,y=40,width=170,height=20)
        
        # seating
        self.seating_var=StringVar()
        lblseating=Label(rcFrame,text="Seating Capacity",font=("Constantia",12,"bold"),bg="#eefbce")
        lblseating.place(x=330,y=40)

        entryseating=Entry(rcFrame,textvariable=self.seating_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryseating.place(x=470,y=40,width=170,height=20)
        
        # weight
        self.weight_var=StringVar()
        lblweight=Label(rcFrame,text="Unladen Weight",font=("Constantia",12,"bold"),bg="#eefbce")
        lblweight.place(x=650,y=40)

        entryweight=Entry(rcFrame,textvariable=self.weight_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryweight.place(x=820,y=40,width=180,height=20)
        
        # color
        self.color_var=StringVar()
        lblcolor=Label(rcFrame,text="Color",font=("Constantia",12,"bold"),bg="#eefbce")
        lblcolor.place(x=10,y=70)

        entrycolor=Entry(rcFrame,textvariable=self.color_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entrycolor.place(x=70,y=70,width=100,height=20)
        
        # regdate
        lblRegdate=Label(rcFrame,text="Date Of Registration",font=("Constantia",12,"bold"),bg="#eefbce")
        lblRegdate.place(x=180,y=70)

        self.entryRegdate=DateEntry(rcFrame,font=("times new roman",11,"bold"),background="#318047",relief=SOLID,bd=1,fg="#f4d03f",justify=CENTER,date_pattern='dd-mm-yyyy')
        self.entryRegdate.place(x=350,y=70,width=150,height=20)
        
        # Valdate
        lblValdate=Label(rcFrame,text="Regn. Valid Upto",font=("Constantia",12,"bold"),bg="#eefbce")
        lblValdate.place(x=510,y=70)

        self.entryValdate=DateEntry(rcFrame,font=("times new roman",11,"bold"),background="#318047",relief=SOLID,bd=1,fg="#f4d03f",justify=CENTER,date_pattern='dd-mm-yyyy')
        self.entryValdate.place(x=650,y=70,width=150,height=20)
        
        # tax
        lbltax=Label(rcFrame,text="Tax",font=("Constantia",12,"bold"),bg="#eefbce")
        lbltax.place(x=810,y=70)

        self.entrytax=DateEntry(rcFrame,font=("times new roman",11,"bold"),background="#318047",relief=SOLID,bd=1,fg="#f4d03f",justify=CENTER,date_pattern='dd-mm-yyyy')
        self.entrytax.place(x=850,y=70,width=150,height=20)
        
        # ===================== Insurance Details Frame ===========================
        insuranceFrame=LabelFrame(self.root,text="INSURANCE DETAILS",font=("times new roman",10,"bold",UNDERLINE),fg="black",bg="#d8ffbe",relief=SOLID,bd=1)
        insuranceFrame.place(x=1030,y=150,width=320,height=120)
        
        # inscompany
        self.inscompany_var=StringVar()
        lblinscompany=Label(insuranceFrame,text="Company Name",font=("Constantia",12,"bold"),bg="#d8ffbe")
        lblinscompany.place(x=10,y=10)
        
        entryinscompany=Entry(insuranceFrame,textvariable=self.inscompany_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryinscompany.place(x=150,y=10,width=160,height=20)
        
        # insurFrom
        self.insurFrom_var=StringVar()
        lblinsurFrom=Label(insuranceFrame,text="Valid From",font=("Constantia",12,"bold"),bg="#d8ffbe")
        lblinsurFrom.place(x=10,y=40)

        entryinsurFrom=Entry(insuranceFrame,textvariable=self.insurFrom_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryinsurFrom.place(x=150,y=40,width=160,height=20)
        
        # insurTo
        self.insurTo_var=StringVar()
        lblinsurTo=Label(insuranceFrame,text="Valid To",font=("Constantia",12,"bold"),bg="#d8ffbe")
        lblinsurTo.place(x=10,y=70)

        entryinsurTo=Entry(insuranceFrame,textvariable=self.insurTo_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryinsurTo.place(x=150,y=70,width=160,height=20)
        
        # ===================== Vehicle Amount Frame ===========================
        commissionFrame=LabelFrame(self.root,text="VEHICLE AMOUNT",font=("times new roman",10,"bold",UNDERLINE),fg="black",bg="#d6eaf8",relief=SOLID,bd=1)
        commissionFrame.place(x=1030,y=270,width=320,height=120)
        
        # vehicleamount
        self.vehicleamount_var=StringVar()
        lblvehicleamount=Label(commissionFrame,text="Vehicle Amount",font=("Constantia",12,"bold"),bg="#d6eaf8")
        lblvehicleamount.place(x=10,y=10)
        
        entryvehicleamount=Entry(commissionFrame,textvariable=self.vehicleamount_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryvehicleamount.place(x=180,y=10,width=130,height=20)
        
        # advance
        self.advance_var=StringVar()
        lbladvance=Label(commissionFrame,text="Advance",font=("Constantia",12,"bold"),bg="#d6eaf8")
        lbladvance.place(x=10,y=40)
        
        entryadvance=Entry(commissionFrame,textvariable=self.advance_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entryadvance.place(x=180,y=40,width=130,height=20)
        
        # balance
        self.balance_var=StringVar()
        lblbalance=Label(commissionFrame,text="Balance",font=("Constantia",12,"bold"),bg="#d6eaf8")
        lblbalance.place(x=10,y=70)
        
        entrybalance=Entry(commissionFrame,textvariable=self.balance_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,fg="#100D4D",justify=CENTER)
        entrybalance.place(x=180,y=70,width=130,height=20)
        
        # Search Section========================
        # Search By vehicle Number
        searchLabelvehicleNum=Label(self.root,text="Search By | Vehicle Number",font=("constantia",10,"bold"),bg="white")
        searchLabelvehicleNum.place(x=1030,y=125)

        self.var_search_vehicleNum=StringVar()
        entrySearchByvehicleNum=Entry(self.root,textvariable=self.var_search_vehicleNum,font=("verdana",10),bd=1,relief=SOLID,width=15,justify=CENTER)
        entrySearchByvehicleNum.place(x=1210,y=126,width=120,height=15)
        entrySearchByvehicleNum.bind("<Key>",self.search_VehicleNum)
        
        # ====================== # Referance Frame===========================
        seller_reference=Frame(self.root,relief=RIDGE,bd=2,bg="white")
        seller_reference.place(x=10,y=400,width=1340,height=50)
        
        lblReference = Label(seller_reference, text="Reference Details", font=("Constantia", 12, "bold"), fg="white", bg="#1a5276", relief=SOLID,bd=1)
        lblReference.place(x=10, y=10)
        
        # # Reference name
        self.refname_var=StringVar()
        lblRefName=Label(seller_reference,text="Name",font=("Constantia",12,"bold"),bg="white")
        lblRefName.place(x=160,y=10)

        entryRefName=Entry(seller_reference,textvariable=self.refname_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryRefName.place(x=220,y=10,width=150,height=20)
        
        # # reference careof
        self.refcareof_var=StringVar()
        lblrefcareof=Label(seller_reference,text="C/o",font=("Constantia",12,"bold"),bg="white")
        lblrefcareof.place(x=400,y=10)

        entryrefcareof=Entry(seller_reference,textvariable=self.refcareof_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryrefcareof.place(x=440,y=10,width=150,height=20)
        
        # reference mobile
        self.refmobile_var=StringVar()
        lblrefmobile=Label(seller_reference,text="Mobile",font=("Constantia",12,"bold"),bg="white")
        lblrefmobile.place(x=610,y=10)

        entryrefmobile=Entry(seller_reference,textvariable=self.refmobile_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryrefmobile.place(x=680,y=10,width=120,height=20)
        
        # reference address
        self.refaddress_var=StringVar()
        lblrefaddress=Label(seller_reference,text="Address",font=("Constantia",12,"bold"),bg="white")
        lblrefaddress.place(x=810,y=10)

        entryrefaddress=Entry(seller_reference,textvariable=self.refaddress_var,font=("times new roman",11,"bold"),relief=SOLID,bd=1,justify=CENTER)
        entryrefaddress.place(x=890,y=10,width=440,height=20)
        
        # ============================ Buttons ========================
        
        # Add
        self.btnAdd=Button(self.root,text="Add Vehicle",command=self.add_vehicle,font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#229954",fg="white")
        self.btnAdd.place(x=10,y=460,width=300,height=30)

        # Update
        self.btnUpdate=Button(self.root,text="Update Details",command=self.update_vehicle,font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#F5B041",state="disabled")
        self.btnUpdate.place(x=350,y=460,width=300,height=30)

        # Delete
        self.btnDelete=Button(self.root,text="Delete Vehicle",command=self.delete_vehicle,font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#F51B1B",fg="white",state="disabled")
        self.btnDelete.place(x=700,y=460,width=300,height=30)
       
        # Clear
        self.btnClear=Button(self.root,text="Clear Fields",command=self.clear,font=("Constantia",12,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#566573",fg="white")
        self.btnClear.place(x=1050,y=460,width=300,height=30)
        
        # Report
        self.btnReport=Button(self.root,text="Generate Record",command=self.generate_seller_report,font=("Constantia",10,"bold"),relief=SOLID,bd=1,cursor="hand2",bg="#566573",fg="white")
        self.btnReport.place(x=830,y=125,width=150,height=18)
        
        # ===================== Treeview Table ========================

        treeFrame=Frame(self.root,relief=RIDGE,bd=2,bg="white")
        treeFrame.place(x=10,y=500,width=1340,height=150)

        self.lblTitle=Label(treeFrame,text="ALL VEHICLES DETAILS",font=("verdana",10,"bold"),bg="#17a589",fg="white")
        self.lblTitle.pack(side=TOP,fill=X)


        scrollx=ttk.Scrollbar(treeFrame,orient=HORIZONTAL)
        scrolly=ttk.Scrollbar(treeFrame,orient=VERTICAL)

        self.sellerTable=ttk.Treeview(treeFrame,columns=("vno","date","seller","cof","idtype","idnum","mob","address",
                                                          "vname","model","mfg","fuel","financed","famount","fbal",
                                                          "chassis","engine","cc","wheelbase","seating","weight","color","dregis","regvalid","tax",
                                                          "insucompany","validf","validto",
                                                          "vamount","adv","balance","refname","refcareof","refmob","refadd"
                                                          ),xscrollcommand=scrollx.set,yscrollcommand=scrolly.set)

        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)

        scrollx.config(command=self.sellerTable.xview)
        scrolly.config(command=self.sellerTable.yview)

        self.sellerTable.heading("vno",text="Vehicle No")
        self.sellerTable.heading("date",text="Date")
        self.sellerTable.heading("seller",text="Seller")
        self.sellerTable.heading("cof",text="C/o")
        self.sellerTable.heading("idtype",text="ID Type")
        self.sellerTable.heading("idnum",text="ID Nuber")
        self.sellerTable.heading("mob",text="Mobile")
        self.sellerTable.heading("address",text="Address")
        self.sellerTable.heading("vname",text="Vehicle Name")
        self.sellerTable.heading("model",text="Model")
        self.sellerTable.heading("mfg",text="Mfg")
        self.sellerTable.heading("fuel",text="Fuel")
        self.sellerTable.heading("financed",text="Finance Details")
        self.sellerTable.heading("famount",text="Finance Amount")
        self.sellerTable.heading("fbal",text="Finance Balance")
        self.sellerTable.heading("chassis",text="Chassis")
        self.sellerTable.heading("engine",text="Engine")
        self.sellerTable.heading("cc",text="CC")
        self.sellerTable.heading("wheelbase",text="Wheel Base")
        self.sellerTable.heading("seating",text="Seating")
        self.sellerTable.heading("weight",text="Weight")
        self.sellerTable.heading("color",text="Color")
        self.sellerTable.heading("dregis",text="Date of Registration")
        self.sellerTable.heading("regvalid",text="Valid Upto")
        self.sellerTable.heading("tax",text="Tax")
        self.sellerTable.heading("insucompany",text="Insurance Company")
        self.sellerTable.heading("validf",text="Valid From")
        self.sellerTable.heading("validto",text="Valid Upto")
        self.sellerTable.heading("vamount",text="Vehicle Amount")
        self.sellerTable.heading("adv",text="Vehicle Advance")
        self.sellerTable.heading("balance",text="Balance")
        self.sellerTable.heading("refname",text="Reference Name")
        self.sellerTable.heading("refcareof",text="Ref Co")
        self.sellerTable.heading("refmob",text="Ref Mobile")
        self.sellerTable.heading("refadd",text="Ref Address")
        
        

        self.sellerTable["show"]="headings"

        self.sellerTable.column("vno",width=100,anchor=CENTER)
        self.sellerTable.column("date",width=100,anchor=CENTER)
        self.sellerTable.column("seller",width=100,anchor=CENTER)
        self.sellerTable.column("cof",width=100,anchor=CENTER)
        self.sellerTable.column("idtype",width=100,anchor=CENTER)
        self.sellerTable.column("idnum",width=100,anchor=CENTER)
        self.sellerTable.column("mob",width=100,anchor=CENTER)
        self.sellerTable.column("address",width=100,anchor=CENTER)
        self.sellerTable.column("vname",width=100,anchor=CENTER)
        self.sellerTable.column("model",width=100,anchor=CENTER)
        self.sellerTable.column("mfg",width=100,anchor=CENTER)
        self.sellerTable.column("fuel",width=100,anchor=CENTER)
        self.sellerTable.column("financed",width=100,anchor=CENTER)
        self.sellerTable.column("famount",width=100,anchor=CENTER)
        self.sellerTable.column("fbal",width=100,anchor=CENTER)
        self.sellerTable.column("chassis",width=100,anchor=CENTER)
        self.sellerTable.column("engine",width=100,anchor=CENTER)
        self.sellerTable.column("cc",width=100,anchor=CENTER)
        self.sellerTable.column("wheelbase",width=100,anchor=CENTER)
        self.sellerTable.column("seating",width=100,anchor=CENTER)
        self.sellerTable.column("weight",width=100,anchor=CENTER)
        self.sellerTable.column("color",width=100,anchor=CENTER)
        self.sellerTable.column("dregis",width=100,anchor=CENTER)
        self.sellerTable.column("regvalid",width=100,anchor=CENTER)
        self.sellerTable.column("tax",width=100,anchor=CENTER)
        self.sellerTable.column("insucompany",width=100,anchor=CENTER)
        self.sellerTable.column("validf",width=100,anchor=CENTER)
        self.sellerTable.column("validto",width=100,anchor=CENTER)
        self.sellerTable.column("vamount",width=100,anchor=CENTER)
        self.sellerTable.column("adv",width=100,anchor=CENTER)
        self.sellerTable.column("balance",width=100,anchor=CENTER)
        self.sellerTable.column("refname",width=100,anchor=CENTER)
        self.sellerTable.column("refcareof",width=100,anchor=CENTER)
        self.sellerTable.column("refmob",width=100,anchor=CENTER)
        self.sellerTable.column("refadd",width=100,anchor=CENTER)
        
    

        self.sellerTable.pack(fill=BOTH,expand=1)
        
        self.sellerTable.bind("<ButtonRelease-1>",self.get_cursor)
        
        self.datetime_update()
        self.show_data()
# ===================================== Functionality ======================================

    def datetime_update(self):
        date_=time.strftime("%d-%m-%Y (%A)")
        time_=time.strftime("%r")
        self.lbldateTime.config(text=f"Date: {str(date_)}\t\t\t\tTime: {str(time_)}")
        self.lbldateTime.after(200,self.datetime_update)
        
    # Show Data
    def show_data(self):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from seller")
            data=cur.fetchall()
            if len(data)!=0:
                self.sellerTable.delete(*self.sellerTable.get_children())
                for i in data:
                    self.sellerTable.insert("",END,values=i)
                    con.commit()
                con.close()
        except Exception as es:
                messagebox.showerror("Error",f"Error Due To:{str(es)}",parent=self.root)
    
    # Get Cursor            
    def get_cursor(self, event=""):
        try:
            row = self.sellerTable.focus()
            content = self.sellerTable.item(row)
            data = content.get("values", [])

            if len(data) >= 31:
                self.vehicleno_var.set(data[0])
                self.entryDate.set_date(data[1])
                self.name_var.set(data[2])
                self.careof_var.set(data[3])
                self.idtype_var.set(data[4])
                self.idnum_var.set(data[5])
                self.mobile_var.set(data[6])
                self.address_var.set(data[7])
                self.vehiclename_var.set(data[8])
                self.model_var.set(data[9])
                self.entrymonthofmfg.set_date(data[10])
                self.fuel_var.set(data[11])
                self.finance_var.set(data[12])
                self.famount_var.set(data[13])
                self.fbalance_var.set(data[14])
                self.chassis_var.set(data[15])
                self.engine_var.set(data[16])
                self.cubuic_var.set(data[17])
                self.wheel_var.set(data[18])
                self.seating_var.set(data[19])
                self.weight_var.set(data[20])
                self.color_var.set(data[21])
                self.entryRegdate.set_date(data[22])
                self.entryValdate.set_date(data[23])
                self.entrytax.set_date(data[24])
                self.inscompany_var.set(data[25])
                self.insurFrom_var.set(data[26])
                self.insurTo_var.set(data[27])
                self.vehicleamount_var.set(data[28])
                self.advance_var.set(data[29])
                self.balance_var.set(data[30])
                self.refname_var.set(data[31])
                self.refcareof_var.set(data[32])
                self.refmobile_var.set(data[33])
                self.refaddress_var.set(data[34])
                self.entryvehicleNo.config(state="readonly")
                self.btnAdd.config(state="disabled")
                self.btnUpdate.config(state="normal")
                self.btnDelete.config(state="normal")
                self.var_search_vehicleNum.set("")
                
        except (IndexError, TypeError, ValueError):
            pass
        
    # Add Data
    def add_vehicle(self):
        if self.vehicleno_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Unique Vehicle Number", parent=self.root)
        elif self.name_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Seller Name", parent=self.root)
        elif self.mobile_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Seller Mobile Number", parent=self.root)
        elif not self.mobile_var.get().isdigit() or len(self.mobile_var.get()) != 10:
            messagebox.showerror("Error", "Please enter a valid Mobile Number of 10 Digits", parent=self.root)
        else:
            try:
                con = sqlite3.connect(database=r'system.db')
                cur = con.cursor()
                
                # Check if vehicle already exists
                cur.execute("SELECT * FROM seller WHERE Vehicle_No = ?", (self.vehicleno_var.get(),))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showwarning("Error", f"Vehicle Number '{self.vehicleno_var.get()}' Already Exists, Try Another Number", parent=self.root)
                else:
                    add = messagebox.askyesno("Add Vehicle", f"Are you sure to Add '{self.vehicleno_var.get()}' to the list?", parent=self.root)
                    if add:
                        cur.execute("""
                            INSERT INTO seller (
                                Vehicle_No, Date, Name, Care_Of, ID_Type, ID_Number, Mobile, Address, 
                                Vehicle_Name, Model, Mfg, Fuel, Finance_Details, Finance_Amount, Finance_Balance, 
                                Chassis, Engine, CC, Wheel_base, Seating, Weight, Color, Registration_Date, 
                                Valid_Upto, Tax, Insurance_Company, Valid_From, Valid_To, Vehicle_Amount, 
                                Advance, Balance, Reference_Name, Reference_Co, Ref_Mobile,Ref_Address
                            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                        """, (
                            self.vehicleno_var.get(),
                            self.entryDate.get(),
                            self.name_var.get(),
                            self.careof_var.get(),
                            self.idtype_var.get(),
                            self.idnum_var.get(),
                            self.mobile_var.get(),
                            self.address_var.get(),
                            self.vehiclename_var.get(),
                            self.model_var.get(),
                            self.entrymonthofmfg.get(),
                            self.fuel_var.get(),
                            self.finance_var.get(),
                            self.famount_var.get(),
                            self.fbalance_var.get(),
                            self.chassis_var.get(),
                            self.engine_var.get(),
                            self.cubuic_var.get(),
                            self.wheel_var.get(),
                            self.seating_var.get(),
                            self.weight_var.get(),
                            self.color_var.get(),
                            self.entryRegdate.get(),
                            self.entryValdate.get(),
                            self.entrytax.get(),
                            self.inscompany_var.get(),
                            self.insurFrom_var.get(),
                            self.insurTo_var.get(),
                            self.vehicleamount_var.get(),
                            self.advance_var.get(),
                            self.balance_var.get(),
                            self.refname_var.get(),
                            self.refcareof_var.get(),
                            self.refmobile_var.get(),
                            self.refaddress_var.get()
                        ))
                        con.commit()
                        self.show_data()
                        messagebox.showinfo("Success", f"Vehicle '{self.vehicleno_var.get()}' Added Successfully", parent=self.root)
                        self.clear()
            except sqlite3.IntegrityError as e:
                messagebox.showerror("Error", f"Integrity Error: {str(e)}", parent=self.root)
            except Exception as e:
                messagebox.showerror("Error", f"Error Due To: {str(e)}", parent=self.root)
            finally:
                if con:
                    con.close()

                
    # Update Data
    def update_vehicle(self):
        if self.name_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Seller Name", parent=self.root)
        elif self.mobile_var.get() == "":
            messagebox.showerror("Error", "Please Enter the Seller Mobile Number", parent=self.root)
        elif not self.mobile_var.get().isdigit() or len(self.mobile_var.get()) != 10:
            messagebox.showerror("Error", "Please enter a valid Mobile Number of 10 Digits", parent=self.root)
        else:
            try:
                con = sqlite3.connect(database=r'system.db')
                cur = con.cursor()

                update = messagebox.askyesno("Update", f"Are you sure to Update Information of '{self.vehicleno_var.get()}'?", parent=self.root)
                if update:
                    cur.execute("""
                        UPDATE seller 
                        SET 
                            Date=?, Name=?, Care_Of=?, ID_Type=?, ID_Number=?, Mobile=?, 
                            Address=?, Vehicle_Name=?, Model=?, Mfg=?, Fuel=?, Finance_Details=?, 
                            Finance_Amount=?, Finance_Balance=?, Chassis=?, Engine=?, CC=?, Wheel_base=?, Seating=?, Weight=?, 
                            Color=?, Registration_Date=?, Valid_Upto=?, Tax=?, Insurance_Company=?, 
                            Valid_From=?, Valid_To=?, Vehicle_Amount=?, Advance=?, Balance=?, Reference_Name=?, Reference_Co=?, Ref_Mobile=?, Ref_Address=?
                        WHERE Vehicle_No=?
                    """, (
                        self.entryDate.get(),
                        self.name_var.get(),
                        self.careof_var.get(),
                        self.idtype_var.get(),
                        self.idnum_var.get(),
                        self.mobile_var.get(),
                        self.address_var.get(),
                        self.vehiclename_var.get(),
                        self.model_var.get(),
                        self.entrymonthofmfg.get(),
                        self.fuel_var.get(),
                        self.finance_var.get(),
                        self.famount_var.get(),
                        self.fbalance_var.get(),
                        self.chassis_var.get(),
                        self.engine_var.get(),
                        self.cubuic_var.get(),
                        self.wheel_var.get(),
                        self.seating_var.get(),
                        self.weight_var.get(),
                        self.color_var.get(),
                        self.entryRegdate.get(),
                        self.entryValdate.get(),
                        self.entrytax.get(),
                        self.inscompany_var.get(),
                        self.insurFrom_var.get(),
                        self.insurTo_var.get(),
                        self.vehicleamount_var.get(),
                        self.advance_var.get(),
                        self.balance_var.get(),
                        self.refname_var.get(),
                        self.refcareof_var.get(),
                        self.refmobile_var.get(),
                        self.refaddress_var.get(),
                        self.vehicleno_var.get()
                    ))

                    con.commit()
                    messagebox.showinfo("Updated", "Information Updated Successfully", parent=self.root)
                    self.show_data()
                    self.clear()
                else:
                    return

                con.close()

            except Exception as es:
                messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)
                
    def delete_vehicle(self):
        if self.vehicleno_var.get() == "":
            messagebox.showerror("Error", "Please Enter Vehicle Number", parent=self.root)
        else:
            try:
                con = sqlite3.connect(database=r'system.db')
                cur = con.cursor()
                
                cur.execute("SELECT * FROM seller WHERE Vehicle_No=?", (self.vehicleno_var.get(),))
                row = cur.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Invalid Vehicle Number", parent=self.root)
                else:
                    delete = messagebox.askyesno("Delete", f"Are you sure to delete record of '{self.vehicleno_var.get()}'?", parent=self.root)
                    if delete:
                        cur.execute("DELETE FROM seller WHERE Vehicle_No=?", (self.vehicleno_var.get(),))
                        con.commit()
                        messagebox.showinfo("Deleted", "Record Deleted Successfully", parent=self.root)
                        self.show_data()
                        self.clear()
                con.close()
            except Exception as es:
                messagebox.showerror("Error", f"Error Due To: {str(es)}", parent=self.root)
                
                
    def clear(self):
    # Set current date in dd-mm-yyyy format
        current_date = datetime.now().strftime('%d-%m-%Y')
        
        self.vehicleno_var.set("")
        self.entryDate.set_date(current_date)
        self.name_var.set("")
        self.careof_var.set("")
        self.idtype_var.set("Select")
        self.idnum_var.set("")
        self.mobile_var.set("")
        self.address_var.set("")
        self.vehiclename_var.set("")
        self.model_var.set("")
        self.entrymonthofmfg.set_date(current_date)
        self.fuel_var.set("Select")
        self.finance_var.set("")
        self.famount_var.set("")
        self.fbalance_var.set("")
        self.chassis_var.set("")
        self.engine_var.set("")
        self.cubuic_var.set("")
        self.wheel_var.set("")
        self.seating_var.set("")
        self.weight_var.set("")
        self.color_var.set("")
        self.entryRegdate.set_date(current_date)
        self.entryValdate.set_date(current_date)
        self.entrytax.set_date(current_date)
        self.inscompany_var.set("")
        self.insurFrom_var.set("")
        self.insurTo_var.set("")
        self.vehicleamount_var.set("")
        self.advance_var.set("")
        self.balance_var.set("")
        self.refname_var.set("")
        self.refcareof_var.set("")
        self.refmobile_var.set("")
        self.refaddress_var.set("")
        self.entryvehicleNo.config(state="normal")
        self.btnAdd.config(state="normal")
        self.btnUpdate.config(state="disabled")
        self.btnDelete.config(state="disabled")
        self.var_search_vehicleNum.set("")
        self.show_data()
        
    # ====================== Search ========================
    # Search VehicleNum
    def search_VehicleNum(self,ev):
        con=sqlite3.connect(database=r'system.db')
        cur=con.cursor()
        try:
            cur.execute("select * from seller where Vehicle_No LIKE '%"+self.var_search_vehicleNum.get()+"%'")
            row=cur.fetchall()
            if len(row)>0:
                self.sellerTable.delete(*self.sellerTable.get_children())
                for i in row:
                    self.sellerTable.insert("",END,values=i)
            else:
                self.sellerTable.delete(*self.sellerTable.get_children())
        except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)
                
    def generate_seller_report(self):
        vehicle_no = self.vehicleno_var.get()
        if not vehicle_no:
            messagebox.showerror("Error", "Please enter a valid Vehicle Number.", parent=self.root)
            return

        conn = sqlite3.connect('system.db')
        cursor = conn.cursor()

        # Fetch required columns based on Vehicle_No
        cursor.execute("""
            SELECT Vehicle_No, Date, Name, Care_Of, ID_Type, ID_Number, Mobile, Address,
                Vehicle_Name, Model, Mfg, Fuel, Finance_Details, Finance_Amount, Finance_Balance, Chassis, Engine,
                CC, Wheel_base, Seating, Weight, Color, Registration_Date, Valid_Upto,
                Tax, Insurance_Company, Valid_From, Valid_To
            FROM seller WHERE Vehicle_No = ?
        """, (vehicle_no,))
        data = cursor.fetchone()
        conn.close()

        if not data:
            messagebox.showerror("Error", "No data found for the provided Vehicle Number.", parent=self.root)
            return
        
        # ✅ Create a directory if not exists in the root folder
        folder = os.path.join(os.getcwd(), "CarsList")
        os.makedirs(folder, exist_ok=True)

        # ✅ Incremental file naming logic to avoid overwriting existing files
        base_file_path = os.path.join(folder, f"Seller_Report_{vehicle_no}.pdf")
        file_path = base_file_path
        counter = 1
        while os.path.exists(file_path):
            file_path = os.path.join(folder, f"Seller_Report_{vehicle_no}_D{counter}.pdf")
            counter += 1

        # ✅ Create PDF document
        doc = SimpleDocTemplate(file_path, pagesize=A4)
        styles = getSampleStyleSheet()
        elements = []

        # ✅ Main Title (KUMAR CARS)
        title = Paragraph("KUMAR CARS", styles['Title'])
        elements.append(title)
        elements.append(Spacer(1, 10))

        # ✅ Date and Time
        current_time = datetime.now().strftime('%d-%m-%Y %I:%M:%S %p (%A)')
        date_time = Paragraph(f"Report generated on: {current_time}", styles['Normal'])
        elements.append(date_time)
        elements.append(Spacer(1, 12))

        # ✅ Seller Personal Details
        personal_details = [
            ["Seller Personal Details", ""],
            ["Name", data[2]],
            ["Care Of", data[3]],
            ["ID Type", data[4]],
            ["ID Number", data[5]],
            ["Mobile", data[6]],
            ["Address", data[7]],
            ["Date", data[1]],
        ]

        personal_table = Table(personal_details, colWidths=[150, 350])
        personal_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ]))
        elements.append(personal_table)
        elements.append(Spacer(1, 12))

        # ✅ Vehicle RC Details
        rc_details = [
            ["Vehicle RC Details", ""],
            ["Vehicle No", data[0]],
            ["Vehicle Name", data[8]],
            ["Model", data[9]],
            ["Mfg", data[10]],
            ["Fuel", data[11]],
            ["Finance Details", data[12]],
            ["Finance Amount", data[13]],
            ["Finance Balance", data[14]],
            ["Chassis", data[15]],
            ["Engine", data[16]],
            ["CC", data[17]],
            ["Wheel Base", data[18]],
            ["Seating", data[19]],
            ["Weight", data[20]],
            ["Color", data[21]],
            ["Registration Date", data[22]],
            ["Valid Upto", data[23]],
            ["Tax", data[24]],
        ]

        rc_table = Table(rc_details, colWidths=[150, 350])
        rc_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ]))
        elements.append(rc_table)
        elements.append(Spacer(1, 12))

        # ✅ Insurance Details
        insurance_details = [
            ["Insurance Details", ""],
            ["Insurance Company", data[25]],
            ["Valid From", data[26]],
            ["Valid To", data[27]],
        ]

        insurance_table = Table(insurance_details, colWidths=[150, 350])
        insurance_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ]))
        elements.append(insurance_table)

        # ✅ Build the PDF
        doc.build(elements)

        # ✅ Success Message
        messagebox.showinfo("Success", f"PDF generated at:\n{file_path}", parent=self.root)

        # ✅ Open the generated file instantly
        if os.path.exists(file_path):
            os.startfile(file_path)  # Opens file using the default PDF viewer on Windows
            
    def on_close(self):
        if messagebox.askokcancel("Exit", "Do you really want to exit?",parent=self.root):
            self.root.destroy()




        
        
        
if __name__=="__main__":
    root=Tk()
    object=SellerSection(root)
    root.mainloop()