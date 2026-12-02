#NUMBER VALIDATION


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
# passkey="python@123"

# while True: 
#  password=input("enter your password ")   
#  if passkey==password:  
#     print("access granted")
#     break
#  else:
#        print ("enter the correct password")
 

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
 
 
 #	Write a program that checks whether a
#    person is eligible for a loan. They must be at 
 #least 18 years old and earn at least TZS 500,000 monthly.
 
 
while True:
      age=int(input("enter your age "))
      if age>=18:
        print ("you are qualified to borrow money")
      while True:
            amount=int(input("enter the amount you want to borrow"))
            if amount<=500000:
              print("you have successfully submit your request wait for a short review we will notify you ") 
              break
            else:
                   ("amount must be below 500,000")
                   
            
      
      else :
            print("you are not qualified to this loan ")
      break
            

     
    
    