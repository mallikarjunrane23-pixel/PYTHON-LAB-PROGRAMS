number=[10,40,20,50,30]
print("original list:",number)
number.insert(2,99)
print("after insert:",number)
number.remove(30)
print("sorted(ascending):",number)
number.remove:()
print("reverse:",number) 

names=("Rahul","Divya","Arjun","Rahul","Meena")
print("tuple of name :",names)
print("total name :",len(names))
print("count of 'Rahul':",names.count("Rahul"))
print("index of 'Arjun':",names.index("Arjun"))
students={"4MT24EC001":"Rahul","4MT24EC002":"Divya"}
print("inital dictinoray :",students)
students["4MT24EC003"]="Arjun"
print("after adding:",students)
students["4MT24EC001"]="Rahul kumar"
print("after updating:")
del students["4MT24EC002"]
print("after deleting :",students)
print("ALL USN's (keys):",list(students.keys()))
print("ALL names(values):",list(students.values()))
def display_list(my_list):
    print("list contents:")
    for item in my_list:
        print("",item)
def display_tuple(my_tuple):
    print("tuple contents:")
    for item in my_tuple:
        print("  ",item)
def display_dict(my_dict):
    print("dictionary contents:")
    for key,value in my_dict.items():
        print("  ",key,"->",value)
display_list([1,2,3])
display_tuple(("red","green","blue"))
display_dict({"a":1,"b":2})        