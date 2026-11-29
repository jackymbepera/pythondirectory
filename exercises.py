#NUMBER VALIDATION
y=int(input("enter the number"))

while True:
 if y>0:    
  break


#NUMBER CHECK 
number=int(input("enter the number"))

if number%2==0:
      print ("the number is even ")
else :
      print("the number is odd")

#NUMBER COUNTDOWN
mynumber=int(input("enter the number"))
if mynumber>1:
      print(mynumber)
      while mynumber>1: 
            mynumber=mynumber-1
            print (mynumber)
      print("done!")

else:
      print ("enter the number greater than 1")

#PASSWORD CHECKER
passkey="python@123"
password=input("enter your password")
while True:    
 if passkey==password:
      print("access granted")
 else:
      print ("enter the correct password")



    
    