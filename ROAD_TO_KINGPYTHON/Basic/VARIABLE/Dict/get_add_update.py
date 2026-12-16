m = {
    1 : "hippo",
    2 : "lookyee",
    4 : "tomtam",
    9 : "punpun"
}

name = m.get(1)
print(name)
print(m[1])
m[1] = "kuy"  #edit
m[100] = "hee" #add
print(m[1])

m.update({1:"g",5:"f",7:"gf",10:"tack"})
print(m)