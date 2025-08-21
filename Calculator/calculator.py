def add(x,y):
    return x+y

def subtract(x,y):
    return x-y

def multiply(x,y):
    return x*y

def divide(x,y):
    if y!=0:
        return x/y
    else:
        return "Cannot divided by zero"
    
print("Welcome to Calculator!")
num1=float(input("Enter the first number:"))
num2=float(input("Enter the second number:"))
op=input("choice operator(+,-,*,/):")

if op=="+":
    print("Result:",add(num1,num2))
elif op=="-":
    print("Result:",subtract(num1,num2))
elif op=="*":
    print("Result:",multiply(num1,num2))
elif op=="/":
    print("Result:",divide(num1,nume2))
else:
    print("Invalid Operator")