data = [1,2,2]
match data:
    case [1,2,3]: print("1 2 3")
    case [2,5,1]:print("2 5 1")
    case []:print("Empty")
    case _:print("Other")