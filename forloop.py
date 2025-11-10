#q1
nums = [1,2,3,4,5,6]

for val in nums:
    print(val)


#q2
vaggies = ["patato" , "tamato", "brinjal" , "chilli"]

for val in vaggies:
    print(val)


#q3

tup = (2,4,6,7,8,0,4)
for val in tup:
    print(val)


#q4

str = "salonieeee"
for char in str:
    print(char)


#5
list = [1 ,4,9 ,16 ,25 ,36 ,49 ,64 ,81 ,100,]
for val in list:
    print(val)



#6

nums = (1 ,4,9 ,16 ,25 ,36 ,49 ,64 ,81 ,100,)
x = 49

idx = 0
for el in nums:
    if(el == x):
        print(" num found at idx", idx)
        break
        idx += 1