n=int(input("how many integers?"))
value=[]
for i in range (n):
    value.append(int(input("enter integers ;")))
numbers=tuple(value)
print("tuple     :",number)
print("maximum value:",max(n))
print("minimum :",min(n))
item=int(input("enter a value to count:"))
print("count   :",numbers.count(item))
item2=int(input("enter a value of find index:"))
print("index     :",numbers.index(item2))

A={1,2,3,4,5}
B={4,5,6,7,8}
print("set A:",A)
print("set B :",B)
print("union          :",A|B)
print("intersection   :",A&B)   
print("difference(A-B):",A-B)
print("symmetric difference:",A^B)
employees={101:"Anil",102:"Bhavya",103:"chetan"}
print("Intial:",employees)
employees[104]="deepa"
print("after add :",employees)
employees[102]="bhavya rao"
print("after update :", employees)
del employees [101]
print("after delete :", employees)
eid=int(input("enter employees ID to search :",))
if eid in employees:
    print("employee found ;",employees [eid])
else:
    print("employees ID not found.")