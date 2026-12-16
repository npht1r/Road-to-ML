def say_hello():
    print("Hello World")

def plus(a,b):
    return a+b

#say_hello()
#x = plus(10,5)
#print(x)

def recur(n):
    if(n < 0):
        return
    if(n == 0):
        print(0)
        return
    print(n,end=",")
    recur(n-1)
    return

X = {4,2,1,5,2}
print(X)