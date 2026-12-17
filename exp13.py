print("     menu     ")
print("1. even or odd ")
print("2. largest three number ")
print("3. multiplication table")
print("4. prime number")
print("5 .exit")
choice=int(input("enter your choice:"))
if choice==1:
    num=int(input("enter a number;"))
if num%2==0:
    print("even")
else: 
    print("odd")
elif choice==2:
    num1=int(input("enter first number;"))
    num2=int(input("enter second number:"))
    num3=int(input("enter the third number:"))
if num1>num2 and num1>num3:
    print(num1,"is the largest number")
elif num2>num1 and num2>num3:
    print(num2,"is the largest number")
else:
print(num3,"is largest number")
    elif choice==3:
num=int(input("enter a number;"))
for i in range(1,11):
    print(num,'*',i,'=',num*i)
elif choice==4:
    num=int(input("enter a number;"))
    if num1>1:
        for i in range(2<num):
            if num%i==0:
                print(num,"is not a prime number")
                break
            else:
                print()
        