import os
from tkinter import messagebox
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors


class boxer:
    desktop = os.path.join(os.path.expanduser('~'), 'Desktop')

    memberclassone = [
        ["Name","Gender", "Club Name", "Age", "Weight", "ID number", "Signature"]
    ]
    memberclasstwo = [
        ["Name","Gender", "Club Name", "Age", "Weight", "ID number", "Signature"]
    ]

    memberclassthree=[
        ["Name","Gender", "Club Name", "Age", "Weight", "ID number", "Signature"]
    ]

    def __init__(self, name,sex,club,age,weight,id_number):
        self.name = name
        self.sex=sex
        self.club = club
        self.age = age
        self.weight = weight
        self.id_number = id_number

    def submit(self):
        if 15 <= self.age <= 18:
            self.memberclassone.append([self.name,self.sex,self.club, self.age, self.weight,self.id_number, ""])
        elif self.age <= 21:
            self.memberclasstwo.append([self.name,self.sex, self.club, self.age, self.weight, self.id_number, ""])
        elif self.age >= 22:
            self.memberclassthree.append([self.name,self.sex, self.club, self.age, self.weight,self.id_number, ""])

    def savepdf(self):
        pdf1_path = os.path.join(self.desktop, "Membersone.pdf")
        pdf2_path = os.path.join(self.desktop, "Memberstwo.pdf")
        pdf3_path = os.path.join(self.desktop, "Membersthree.pdf")

        pdf1 = SimpleDocTemplate(pdf1_path, pagesize=A4)
        pdf2 = SimpleDocTemplate(pdf2_path,pagesize=A4)
        pdf3 = SimpleDocTemplate(pdf3_path,pagesize=A4)

        table1 = Table(self.memberclassone)
        table2 = Table(self.memberclasstwo)
        table3 = Table(self.memberclassthree)

        style= TableStyle([
            ('GRID',(0,0),(-1,-1),1,colors.black),
            ('ALIGN',(0,0),(-1,-1),'CENTER'),
            ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold')
        ])
        table1.setStyle(style)
        table2.setStyle(style)
        table3.setStyle(style)

        pdf1.build([table1])
        pdf2.build([table2])
        pdf3.build([table3])

        # messagebox.showinfo("Success", "PDFs saved to Desktop!")

        print(self.memberclassone,self.memberclasstwo,self.memberclassthree)