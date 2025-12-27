import tkinter as tk
from boxclass import boxer

def handle_submit():
    name=str(nametxt.get())
    sex = gender.get()
    clubname=str(clubnametxt.get())
    age=int(agetxt.get())
    weight=float(Weighttxt.get())
    id_number=str(IDtxt.get())


    nametxt.delete(0,tk.END)
    clubnametxt.delete(0,tk.END)
    agetxt.delete(0,tk.END)
    Weighttxt.delete(0,tk.END)
    IDtxt.delete(0,tk.END)


    member=boxer(name,sex,clubname,age,weight,id_number)
    member.submit()

def handle_save():
    name=str(nametxt.get())
    sex = gender.get()
    clubname=str(clubnametxt.get())
    age=int(agetxt.get())
    weight=float(Weighttxt.get())
    id_number=str(IDtxt.get())

    nametxt.delete(0,tk.END)
    clubnametxt.delete(0,tk.END)
    agetxt.delete(0,tk.END)
    Weighttxt.delete(0,tk.END)
    IDtxt.delete(0,tk.END)

    member=boxer(name,sex,clubname,age,weight,id_number)
    member.submit()
    member.savepdf()

root =tk.Tk()

root2 = tk.Tk()
root2.geometry('550x550')
root2.title("Learning Window")
root2.resizable(False,False)
nametxt = tk.Entry(root2,font=('Arial',15),width=50)
nametxt.place(relx=0.23,rely=0.225, anchor='nw')




root.title('Register Form')
root.geometry('750x550')
root.resizable(False,False)
logo=tk.PhotoImage(file=r'C:\Users\Saranga\Desktop\Boxer Class\logo\bxlogo01.png')
root.iconphoto(True,logo)
lable2 =tk.Label(root2,text='Boxing Registration',font=('Arial',35,'bold'))
lable2.place(relx=0.5,rely=0.1, anchor='center')

lable =tk.Label(root,text='Boxing Registration',font=('Arial',25,'bold'))
lable.place(relx=0.5,rely=0.1, anchor='center')

namelb=tk.Label(root,text='Name :',font=('Arial',15))
namelb.place(relx=0.05,rely=0.22, anchor='nw')
nametxt = tk.Entry(root,font=('Arial',15),width=50)
nametxt.place(relx=0.23,rely=0.225, anchor='nw')

clubnamelb=tk.Label(root,text='Club Name :',font=('Arial',15))
clubnamelb.place(relx=0.05,rely=0.32, anchor='nw')
clubnametxt = tk.Entry(root,font=('Arial',15),width=50)
clubnametxt.place(relx=0.23,rely=0.325, anchor='nw')

agelb=tk.Label(root,text='Age :',font=('Arial',15))
agelb.place(relx=0.05,rely=0.42, anchor='nw')
agetxt = tk.Entry(root,font=('Arial',15),width=50)
agetxt.place(relx=0.23,rely=0.425, anchor='nw')

Weightlb=tk.Label(root,text='Weight(kg) :',font=('Arial',15))
Weightlb.place(relx=0.05,rely=0.52, anchor='nw')
Weighttxt = tk.Entry(root,font=('Arial',15),width=50)
Weighttxt.place(relx=0.23,rely=0.525, anchor='nw')

IDlb=tk.Label(root,text='ID Number :',font=('Arial',15))
IDlb.place(relx=0.05,rely=0.62, anchor='nw')
IDtxt = tk.Entry(root,font=('Arial',15),width=50)
IDtxt.place(relx=0.23,rely=0.625, anchor='nw')

genderlb= tk.Label(root, text='Gender :',font=('Arial',15))
genderlb.place(relx=0.05,rely=0.725, anchor='nw')

gender=tk.StringVar(value='Male')
male_rb=tk.Radiobutton(root,text='Male',variable=gender,value='Male',font=('Arial',15))
male_rb.place(relx=0.23,rely=0.725, anchor='nw')
female_rb=tk.Radiobutton(root,text='Female',variable=gender,value='Female',font=('Arial',15))
female_rb.place(relx=0.34,rely=0.725, anchor='nw')

submitbtn =tk.Button(root,
                     text='Submit',
                     font=('Arial',18),
                     bg='lightblue',
                     bd=0,
                     width=15,
                     height=2,
                     command=lambda: handle_submit()
                     )
submitbtn.place(relx=0.3,rely=0.89, anchor='center')

savebtn =tk.Button(root,
                     text='Save',
                     font=('Arial',18),
                     bg='lightblue',
                     bd=0,
                     width=15,
                     height=2,
                   command= lambda: handle_save()
                   )
savebtn.place(relx=0.7,rely=0.89, anchor='center')

root.mainloop()