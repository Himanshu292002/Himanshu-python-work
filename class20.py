from tkinter import*
root=Tk()
root.geometry("480x600")
root.title("calculator")
root.resizable(False,False)
calculator=Entry(root,font=("impact",30),fg="white").pack()

btn1=Button(root,text="del",font=("impact",30),fg="red")
btn1.place(x=60,y=80)


btn2=Button(root,text="clr",font=("impact",30),fg="black")
btn2.place(x=170,y=80)


btn3=Button(root,text="%",font=("impact",30),fg="black")
btn3.place(x=270,y=80)


btn4=Button(root,text="/",font=("impact",30),fg="yellow")
btn4.place(x=360,y=80)


btn5=Button(root,text="7",font=("impact",30),fg="black")
btn5.place(x=70,y=180)


btn6=Button(root,text="8",font=("impact",30),fg="black")
btn6.place(x=170,y=180)


btn8=Button(root,text="9",font=("impact",30),fg="black")
btn8.place(x=270,y=180)


btn9=Button(root,text="*",font=("impact",30),fg="black")
btn9.place(x=360,y=180)


btn10=Button(root,text="4",font=("impact",30),fg="black")
btn10.place(x=65,y=280)


btn11=Button(root,text="5",font=("impact",30),fg="black")
btn11.place(x=170,y=280)


btn12=Button(root,text="6",font=("impact",30),fg="black")
btn12.place(x=270,y=280)


btn13=Button(root,text="-",font=("impact",30),fg="black")
btn13.place(x=365,y=280)


btn14=Button(root,text="1",font=("impact",30),fg="black")
btn14.place(x=70,y=390)


btn15=Button(root,text="2",font=("impact",30),fg="black")
btn15.place(x=170,y=390)

btn16=Button(root,text="3",font=("impact",30),fg="black")
btn16.place(x=270,y=390)


btn17=Button(root,text="+",font=("impact",30),fg="black")
btn17.place(x=360,y=390)


btn18=Button(root,text="0",font=("impact",30),fg="red")
btn18.place(x=70,y=499)

btn19=Button(root,text="=",font=("impact",30),fg="blue")
btn19.place(x=270,y=499)

root.mainloop()