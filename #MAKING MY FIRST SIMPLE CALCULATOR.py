#MAKING MY FIRST SIMPLE CALCULATOR
a=int(input("enter the first number"))
b=int(input("enter the sedcond number"))
print("select the opreation you want to perform")
print("1.Addition")
print("2.Subtraction")
print('3.Multiplication')
print("4.Division")
choice= input("Enter your choice(1/2/3/4):")
if choice == '1' :
    print("You have chosen addition")
    print("your answer is",a+b)
elif choice == '2' :
    print("You have chosen subtraction")
    print("your answer is",a-b)
elif choice == '3' :
    print("You have chosen multiplication")
    print("your answer is",a*b)        
elif choice == '4' :
    print("You have chosen divison")
    print("your answer is",a/b)
    
else:
    print("Invalid input")