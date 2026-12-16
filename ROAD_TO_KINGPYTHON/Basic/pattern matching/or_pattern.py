x = 7

match x:
    case 1 | 4 | 5 | 6 | 7: print("hello")
    case 2: print("bye bye")
    case 3: print("good job!")
    case None: print("Nooo!")
    case _: print("Try Again") #default case