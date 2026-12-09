# #PROJECT 1:PERSONAL GREETING
# # Ask for a person's name and age.
# # Display a personalised greeting and the year they will turn 100. 
# # Tricky challenge: Handle blank names and negative ages. 
 
# name=str(input("enter your name "))

# while True:
#     age=int(input("enter your age "))
#     if age<0:
#         print ("age must be a positive number")
#     else:
#         break
    
    
# print("__________________")
# def myfunction():
#     new_age=100-age
#     year=2026+new_age
#     return year
    
# print (f"GOOD MORNING {name}")
# print ("you will turn 100 years in  " ,myfunction())



# #PROJECT 2: NUMBER ANALYSER
# #Problem description: Read an integer and report whether it is positive,
# # negative or zero, and even or odd.
# #Tricky challenge: Test zero, negative values and very large 
# # integers(AM NOT WELL HERE )

# while True:
#    mynumber=int(input("enter the number"))
#    while True:
#         mynumber=int(input("enter the number"))
#         if mynumber>1000:
#             print("you have very large integer ,enter the integer below 1000")
#         break
#    if mynumber>0 and mynumber%2==0:
#        print ("the number is positive  and also the number is even")
#    elif mynumber<0 and mynumber%2==0:
#        print("the number is negative and also the number is even")
#    if mynumber<0 and mynumber%2!=0:
#           print("the number is negative and also the number is odd")
#    elif mynumber>0 and mynumber%2!=0:
#           print ("the number is positive and also the number is odd")
#    elif mynumber==0:
#        print("the number is zero")
   
#    break

#PROJECT 3: LARGEST OF THREE NUMBERS(PASS THROUGH THIS AGAIN JACKY)
#Problem description: Ask for three numbers and display the largest one.
#Tricky challenge: Handle ties, including when all three numbers are equal

# numberone=print (int(input("enter the first number")))

# numbertwo=print (int(input("enter the second number")))

# numberthree=print (int(input("enter the third  number")))

# if numberone>numbertwo and numberone>numberthree:
#     print("number one is the largest number of all")
# elif numbertwo>numberone and numbertwo>numberthree:
#     print("number two is the largest number of all")
# elif numberthree>numberone and numberthree>numbertwo:
#     print("number three is the largest number of all")   
# elif numberone==numbertwo==numberthree:
#     print ("all numbers are equal")
# else:
#    print("enter the number")   
   
#Problem description: Read marks from 0 to 100 and 
# assign grades using a grading scale you define.
#Tricky challenge: Reject values outside the valid range
# and explain the grade boundaries.

score=int(input("enter your score"))
if 80<=score<=100:
    print("grade A")
elif 65<=score<=79:
    print ("grade B")
elif 55<=score<=64:
    print("grade C")
elif 45<=score<=54:
    print("grade E")
elif 35<=score<=44:
    print("grade E")
elif 0<=score<35:
    print ("FAIL  grade F")
elif score<0:
    print ("enter the valid scores")
    
#Problem description: Ask for a number and print its multiplication table from 1 to 12.
#Tricky challenge: Let the user choose the ending multiplier 

    

