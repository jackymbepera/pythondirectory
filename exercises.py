# #NUMBER VALIDATION


# while True:
#  y=int(input("enter the number"))
#  if y>0:    
#   break
#  else:
#   print("enter the number greater than 0")


# #NUMBER CHECK 
# number=int(input("enter the number"))

# if number%2==0:
#       print ("the number is even ")
# else :
#       print("the number is odd")

# #NUMBER COUNTDOWN
# mynumber=int(input("enter the number"))
# if mynumber>1:
#       print(mynumber)
#       while mynumber>1: 
#             mynumber=mynumber-1
#             print (mynumber)
#       print("done!")

# else:
#       print ("enter the number greater than 1")

# #PASSWORD CHECKER
# import time
# passkey="python@123"
# count=0

# while True:
#    password=input("enter your password ")   
#    if passkey==password:  
#            print("access granted")
   
        
       
#    else:
#         count += 1
#         print("Incorrect password")
#         print("Attempts remaining:", 3 - count)
        
#    if count==3:
#      print("acount is locked ,try again after a minute")
#      time.sleep(60)
#      count=0
#      print("you may now try again to enter your password")
 

# #HAPPY BIRTHDAY
# def happy_birthday(name,age):
#      print(f"happy birthay {name}") 
#      print(f"happy birthay to you ") 
#      print(f"you are {age}years old ") 
#      print("congratulations")
     
     
# birthday={
#       "name1":{"name":"jack" ,"age":23},
#       "name2":{"name":"joe" ,"age":22},
#       "name3":{"name":"kelly" ,"age":24}
#                }

# for name in birthday.values():
      
#  happy_birthday(name["name"] , name["age"])
 
 
#  #	Write a program that checks whether a
# #    person is eligible for a loan. They must be at 
#  #least 18 years old and earn at least TZS 500,000 monthly.
 
# while True:
#       age=int(input("enter your age "))
#       if age>=18:
#         print ("you are qualified to borrow money")
#         while True:
#             amount=int(input("enter the amount you want to borrow"))
#             if 10000<amount<=1000000:
#               print("you have successfully submit your request wait for a short review we will notify you ") 
#               break
#             else:
#                   print ("amount must be below 500,000")                         
#       else :
#             print("you are not qualified to this loan ")
#       break


#SIMPLE CALCULATOR
# Create a calculator that allows the user to select addition, 
# subtraction, multiplication or division.
# print("________A SIMPLE CALCULATOR______")

# first_number=int(input("enter the number"))

# second_number=int(input("enter the number"))

# operation=["+","-","/","*"]
# for i in operation():
#       while True:
#        if operation=="+":
#              answer=first_number+second_number
#        elif operation=="-":
#              answer=first_number-second_number
#        elif operation=="*":
#              answer=first_number*second_number
#        elif operation=="/":
#                     answer=first_number/second_number
#        else:
#              break

#EXCEPTION HANDLING
try:
 number1=int(input("enter the first number"))
 number2=int(input("enter the second number"))
except ValueError:
  print("enter the integers")
try:
 answer=number1/number2
 print (f"the answer is {answer}")
except ZeroDivisionError:
  print("dividing by zero is mathematically undifined")
      
      




            

     
    
    