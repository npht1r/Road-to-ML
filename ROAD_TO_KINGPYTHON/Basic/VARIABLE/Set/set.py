A = {1,2,3}
B = {3,4,5}
C = {6,7,8}

#C.add(10)
#A.update(C)
#C.remove(6)
#C.discard(8)

#print(A | B)
#print(A & B)
#print(A - B)
#print(B - A)
#print(A ^ B)
#print(A)
#print(B)
#print(C)

a = frozenset({1,2,3,4,5})
b = frozenset({5,6,7,8,9})

c = a | b
z = a.copy()

print(c)
print(z)

print(a.isdisjoint(b))
print(a.issubset(b))
print(a.issuperset(b))
