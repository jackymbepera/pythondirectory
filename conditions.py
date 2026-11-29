x=int(input("enter the first number"))

y=int(input("enter the second number"))



if x < y :
    print("first number  is small")
    
elif x>y :
    print ("second number  is small")
    
elif x==y :
    print ("first number and second number  are the same ")
    
    
n=int(input("enter the number"))
if n % 2==0:
    print("the number is even ")
else:
    print("the number is odd")
    
    
    def main():
       n=int(input("enter the number"))
       if is_even(n)==True:
         print("the number is even")
       else :
            print("the number is odd")
            
    def is_even(m):
        if m % 2==0:
         return True
        else:
         return False
     
    main()
        
                 
