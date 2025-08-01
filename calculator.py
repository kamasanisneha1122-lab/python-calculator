def add(x,y):
  return  x+y
def subtract(x,y):
  return x-y
def multiply(x,y):
  return x*y
def divide(x,y):
  if y !=0:
     return x/y
  else:
      return "cannot divide by zero"
print("select operation: + - * /")
choice=input("Enter choice:")
a=float(input("Enter first number:"))
b=float(input("Enter second number:"))
if choice=='+' :
    print("Result :",add(a,b))
elif choice=='-' :
    print("Result :",subtract(a,b))
elif choice=='*' :
    print("Result :",multiply(a,b))
elif choice=='/' :
    print("Result :",divide(a,b))
else:
    print("Invalid input")
