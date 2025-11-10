#type conversion
a = 2
b = 2.4

sum = a + b
print(sum)

a = "2"
b = "2.5"
sum = a + b
print(sum) #error bcs str val

#type conversion
a = int("2")
b = 6
print(type(a))
print(a + b )

a = float("2.5")
b = 4
print(type(a))
print(a + b)

a = 2.5
a = str(a)

print(type(a))
