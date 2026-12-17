def arith(a,b):
    print("addition:",a+b)
    print("substraction:",a-b)
    print("multiplication:",a*b)
    print("division:",a/b)
    return a+b,a-b,a*b,a/b
a=int(input("enter first number:"))
b=int(input("enter second number:"))
arith(a,b)