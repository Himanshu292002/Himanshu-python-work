from tkinter import *
from tkinter import messagebox

root=Tk()
root.geometry("1000x700+200+20")
root.title(" welcome")
root.resizable(0,0)
Label(root,text="Login Form",font=("impact",30),fg="orange").pack()

def cancel():
    exit()

def submit():
    messagebox.showinfo("Informantion","data submitted succesfully")


Label1=Label(root,text="Entery id:",font=("impact",30),fg="blue")
Label1.place(x=50,y=80)
id_entry=Entry(root,font=("impact",30),fg="blue")
id_entry.place(x=300,y=80)

Label2=Label(root,text="Enter name:",font=("impact",30),fg="blue")
Label2.place(x=50,y=160)
name_entry=Entry(root,font=("impact",30),fg="blue")
name_entry.place(x=300,y=160)


Label3=Label(root,text="Entry course",font=("impact",30),fg="blue")
Label3.place(x=50,y=240)
course_entry=Entry(root,font=("impact",30),fg="blue")
course_entry.place(x=300,y=240)

Label4=Label(root,text="Enter Gender",font=("impact",30),fg="orange")
Label4.place(x=50,y=320)
ch1=Checkbutton(root,text="Male",font=("impact",30),fg="blue")
ch1.place(x=300,y=320)
ch2=Checkbutton(root,text="Female",font=("impact",30),fg="blue")
ch2.place(x=500,y=320)

var1=IntVar()
Label5=Label(root,text="Enter hobbies",font=("impact",30),fg="orange")
Label5.place(x=50,y=400)
r1=Radiobutton(root,text="Coding",font=("impact",30),fg="blue",variable=var1,value=1)
r1.place(x=300,y=400)
r2=Radiobutton(root,text="Travelling",font=("impact",30),fg="blue",variable=var1,value=2)
r2.place(x=500,y=400)

btn1=Button(root,text="sumbit",font=("impact",30),fg="green",command=submit)
btn1.place(x=300,y=480)
btn2=Button(root,text="cancel",font=("impact",30),fg="green",command=cancel)
btn2.place(x=550,y=480)
root.mainloop()
 