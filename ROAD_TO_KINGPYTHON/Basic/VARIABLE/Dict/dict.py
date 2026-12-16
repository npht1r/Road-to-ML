dic = {
    1 : "hippo",
    2 : "rocky",
    3 : "pond"
}

print(dic[1])

dic[1] = "kuy"  #edit



dic[10] = "hee"  # add

print(dic[10])

del dic[3]

for i in dic:
    print(i)

for i in dic.values():
    print(i)

for a,b in dic.items():
    print(a,b)

print(dic.get(5))
dic[1] = "fuckyou"
print(dic.get(1))