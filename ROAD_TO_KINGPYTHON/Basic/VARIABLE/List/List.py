list = ["kuy","hee","tad"]
#x ,y ,z = list
#print(x,y,z)

n = len(list)
#print(n)

list1 = ["abc", 34, True, 40, "male"]

#print(type(list1))

#thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
#print(thislist[-1])
#print(thislist[2:5])


thislist = ["apple", "banana", "cherry"]
if "appe" in thislist:
  print("Yes, 'apple' is in the fruits list")

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:4] = ["blackcurrant", "watermelon"]
#print(thislist)

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[0:4] = ["kuy"]
#print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist.insert(1, "watermelon")
#print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
#print(thislist)

thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
#print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
#print(thislist)

thislist = ["apple", "banana", "cherry"]
thislist.pop(1)
thislist.pop()
#print(thislist)

thislist = ["apple", "banana", "cherry"]
del thislist[2]
del thislist[1]
del thislist[0]
#print(thislist)

l = ["apple", "banana", "cherry"]
del l
# l หายไปเลย

thislist = ["apple", "banana", "cherry"]
thislist.clear()
#print(thislist)


list = [1,2,3,4,5,6,7,8,9,10]
#for i in list:
#  print(i, end=" ")

#for i in range(len(list)):
#  print(list[i],end=" ")


fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

#for x in fruits:
  #if "a" in x:
    #newlist.append(x)

#print(newlist)

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
#print(newlist)

list = [1,2,3,4,5,6,7,8,9,10]
even = [x for x in list if x%2 == 0]
#print(even)


list = [1,2,3,4,5]
new = [x for x in list]
#print(new)

arr = [x for x in range(1,11,2)]
#print(arr)

arr = [2,4,1,5,6,2,5,1]
arr.sort()
#print(arr)

thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
#print(thislist)

arr.sort(reverse=True)
thislist.sort(reverse=True)

#print(arr)
#print(thislist)


def myfunc(n):
  return abs(n)

thislist = [100, -50, 65, -82, 23]
thislist.sort(key = myfunc)
#print(thislist)


thislist = ["banana", "Orange", "Kiwi", "cherry"]
list = [1,2,3,4,5,6,7,8,9,10]
list.reverse()
thislist.reverse()
#print(thislist)
#print(list)


thislist = ["apple", "banana", "cherry"]
mylist = thislist
mylist[0] = "kuy"
#print(thislist)

thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
mylist[0] = "kuy"
#print(thislist)


list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
list3 = list1 + list2
#print(list3)


fruits = [4, 55, 64, 32, 16, 31]
x = fruits.index(32)
#print(x)


points = [1, 4, 2, 9, 9, 8, 9, 3, 1]
x = points.count(9)
#print(x)

