############## ATM MACHINE  ##########     
cash=50000
pin=1002
print("plz insert ATM card",)
while True:
 a=int(input("enter pin:"))
 if(a==pin):
      print("pin entered successfully")
      break
 elif(a!=pin):
      print("Try Again! You Entered Wrong Pin")
      
b=int(input("enter a amount to withdraw:"))
if(b>cash):
    print("Amount not available")
elif(b<cash):
      print("amount withdraw successfully:",b)
else:
      print("undefined")
      

      
      