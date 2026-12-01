from tkinter import *
from datetime import date
from tkinter import messagebox
root=Tk()
root.geometry("1000x600+150+20")  
root.title("Age calculator")           
def calculate():
    today=date.today()
    birthdate=date(int(YearEntry.get()),int(MonthEntry.get()),int(DayEntry.get()))
    age=today.year-birthdate.year-((today.month,today.day)<(birthdate.month,birthdate.day))
    messagebox.showinfo("information",f"{NameEntry.get()}your age is {age}")
    Label(root,text=f"{NameEntry.get()} your age is {age}",font=("Impact",30),bg="grey",fg="yellow").place(x=50,y=500) 

Label(root,text="Age calculator",font=("Impact",30),bg="grey",fg="yellow").pack()  


Label(root,text="Enter Name:",font=("Impact",30),bg="grey",fg="blue").place(x=100,y=80)
NameEntry=Entry(root,font=("Impact",30),bg="grey",fg="black")
NameEntry.place(x=400,y=80)
Label(root,text="Enter Month:",font=("Impact",30),bg="grey",fg="blue").place(x=100,y=160)
MonthEntry=Entry(root,font=("Impact",30),bg="grey",fg="black")
MonthEntry.place(x=400,y=160)
Label(root,text="Enter yera:",font=("Impact",30),bg="grey",fg="blue").place(x=100,y=240)
YearEntry=Entry(root,font=("Impact",30),bg="grey",fg="black")
YearEntry.place(x=400,y=240)
Label(root,text="Enter day:",font=("Impact",30),bg="grey",fg="blue").place(x=100,y=320)
DayEntry=Entry(root,font=("Impact",30),bg="grey",fg="black")
DayEntry.place(x=400,y=320)

Button(root,text="Calculate Age",font=("Impact",30),bg="grey",fg="blue",command=calculate).place(x=400,y=400)


root.mainloop()



























