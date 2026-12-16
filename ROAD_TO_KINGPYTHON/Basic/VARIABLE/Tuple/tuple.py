a, b = (10, 20)
#print(a, b)
#print(type(a))
#print(type(b))

x, y = (1,2)
b = (1,2,3,4,5)

a = (x,y)

#print(a)

arr = [(1,2),(7,7),(2,3),(9,9)]
#for a,b in arr:
#    print(a,b)

a = (1,[2,3,4])
a[1][0] = 123

#for i in range(len(a[1])):
#    print(a[1][i])

c = (1,2,3,4,5,6,7,8,9,10)
b = list(c)
b[0] = 16
c = tuple(b)

#print(c)

one_tuple = (1,)

x = (1,2,3,4,5,6,7,8,9)
y = (10,)
x += y
#print(x)
x = list(x)
x.remove(10)
x = list(x)
#print(x)



fruits = ["apple", "banana", "cherry","kuy",'hee',"fuck"]

(green, *yellow, red) = fruits

#print(green)
print(yellow)
print(red)