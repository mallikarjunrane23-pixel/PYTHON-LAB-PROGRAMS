import mymath2

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", mymath2.add(a, b))
print("Subtraction:", mymath2.subtract(a, b))
print("Multiplication:", mymath2.multiply(a, b))

if b != 0:
    print("Division:", "%.2f" % mymath2.divide(a, b))
else:
    print("Division not possible")