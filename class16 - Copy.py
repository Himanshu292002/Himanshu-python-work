from tkinter import *

root=Tk()
root.geometry("1000x600+150+20")  
root.resizable(False,False)        
root.title("Login Page")           

root['bg']='white'                 

Label(root,text="Student Registration Form",font=("Impact",30),bg="grey",fg="blue").pack()  #pack means center me aayega text

# Label(root,text="Student Registration Form").place(x=20,y=20)
# Label(root,text="Student Registration Form").grid(row=0,column=0)

Label(root,text="Enter name:",font=("Impact",30),bg="grey",fg="blue").place(x=100,y=80)
name=Entry(root,font=("Impact",30),bg="grey",fg="blue",border=2,borderwidth=3)
name.place(x=400,y=80)
Label(root,text="Enter course:",font=("Impact",30),bg="grey",fg="blue").place(x=100,y=160)
course=Entry(root,font=("Impact",30),bg="grey",fg="blue",border=2,borderwidth=3)
course.place(x=400,y=160)
Label(root,text="Enter address:",font=("Impact",30),bg="grey",fg="blue").place(x=100,y=240)
address=Entry(root,font=("Impact",30),bg="grey",fg="blue",border=2,borderwidth=3)
address.place(x=400,y=240)

Button(root,text="Submit",font=("Impact",30),bg="grey",fg="blue").place(x=200,y=320)
Button(root,text="Cancel",font=("Impact",30),bg="grey",fg="blue").place(x=500,y=320)

root.mainloop()


