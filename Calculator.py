def addition(x,y):
    return x+y
def subtraction(x,y):
    return x-y
def multiply(x,y):
    return x*y
def division(x,y):
    return x/y
print("~~~~~~This is a Simple calculator~~~~~~")
op=input("Enter the operation which u want to do(+,-,*,/):")
print("Enter any two numbers:")
x=float(input())
y=float(input())
if op=='+':
    result=addition(x,y)
elif op=='-':
    result=subtraction(x,y)
elif op=='*':
    result=multiply(x,y)
elif op=='/':
    result=division(x,y)
else:
    print("invalid")
print('x=',x,"\n y=",y)
print("result=",result)

