score = int(input("input your score : "))
print("your score is ",score)

match score:
    case 100 : print("You Full")
    case score if score>=50 and score<100 : print("You Pass") # Guard
    case _: print("You Fail")