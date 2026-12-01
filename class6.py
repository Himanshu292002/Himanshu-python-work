a=8
if a>5:
      print("ok")
else:
      print("not ok")

a=int(input("Enter no."))
if a>10:
      print("postive no.")
else:
      print("negative no.")

a=int(input("Enter no."))
if a%6==0:
      print("even no.")
else:
      print("odd no.")
    
a=int(input("enter no."))
if a==0:
      print("zero")
elif a>0:
      print("positive no.")
else:
      print("negative no.")

color=input("enter color:")
if color=="red":
      print("stop")
elif color=="yellow":
      print("be ready")
elif color=="green":
      print("go")
else:
      print("invalid color")      

username=input("enter username:")
passwords=int(input("enter passwords"))
if username=="shivu"and passwords==3456:
      print("valid username and valid passwords")
elif username!="shivu"and passwords==3456:
      print("invalid username and valid passwords")
elif username=="shivu" and passwords!=3456:
      print("valid username and invalid passwords")
else:
      print("invalid both")