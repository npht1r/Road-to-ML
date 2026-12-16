customers = [
    {"name" : "hippo","age" : 20,"role" : "student"},
    {"name" : "lookyee","age" : 18,"role" : "student"},
    {"name" : "pond","age" : 21,"role" : "teacher"}
]

id = int(input("input id : "))
print(f"Hello Customer {customers[id]["name"]}")

match customers[id]:
    case {"role" : "student"} : print("Yes")
    case _: print("No")
