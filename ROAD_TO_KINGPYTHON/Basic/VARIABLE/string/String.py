b = "Hello, World!"
#print(b[0:4])
#print(b[2:])
#print(b[:5])
#print(b[2])

a = "hellow3orld"
#print(a.upper())
#print(a.lower())

#print(a.isupper())
#print(a.islower())

#print(a.isalpha())

a = " Hello, World!     "
#print(a.strip() + "a")
#print(a + "a")

a = "HeHlH, WHrld!"
#print(a.replace("H", "J"))

a = "Hello, World!"
l = a.split(",")
#print(l)

#for i in l:
#    print(i)

a = "Hello"
b = "World"
c = a + b
#print(c)
c = a + " " + b
#print(c)

age = 36
txt = f"My name is John, I am {age} fuck"
#print(txt)

price = 59
txt = f"The price is {price:.2f} dollars"
#print(txt)

txt = "We are the so-called \"Vikings\" from the north."
#print(txt)

txt = "We are the so-called \'Vikings\' from the north."
#print(txt)

txt = "Hello\rWorld!"
#print(txt) 

txt = "Hello\tWorld!"
#print(txt) 

txt = "Hello               \b\b\b\b\b\b\b\b\b\b\b\b\b\b\bWorld!"
#print(txt)


txt = "\110\145\154\154\157"
#print(txt)   OCT


txt = "\x48\x65\x6c\x6c\x6f"
#print(txt)   HEX


txt = ("hippo","pond","chef","google")
txt = "&".join(txt)
print(txt)
print(type(txt))