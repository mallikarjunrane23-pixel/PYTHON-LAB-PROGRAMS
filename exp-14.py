
num=int(input("enter a number:"))
i=0
factorial=1
for i in range(1,num+1):
    factorial=factorial*i
print(f"factorial of {num} is {factorial}")

print("\n Simple intrest calculator ")
def simpint(principle,year,rate):
    si=(principle*year*rate)/100
    return si
principle=float(input("enter the principle amount"))
year=int(input("enter number of years"))
rate=float(input("enter the rate of intersect"))
si=simpint(principle,year,rate)
print(f"simple intersect is :{si}")

print("\n lambda function to find the square of a number")
square=lambda x:x**2
num=float(input("enter a number:"))
print(f"square of {num} is {square(num)}")
def add(a,b):
    return (a+b) 
def subtract(a,b):
    return(a-b)
def multiply(a,b):
    return(a*b)
def divide (a,b):
    return(a/b)
import mymath
a=float(input("enter first number:"))
b=float(input("enter second number:"))
print("additon:",mymath.add(a,b))
print("subtraction:",mymath.subtract(a,b))
print("multiplication:",mymath.multiply(a,b))
print("division:",mymath.divide(a,b))

