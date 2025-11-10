#endswsith 
str  = "i am studing python from apna college"
print(str.endswith("ege")) #true
print(str.endswith("pyt")) #false

#capitalize
str  = "i am studing python from apna college"
print(str.capitalize()) #true
str = str.capitalize
print(str) 

#replace
str  = "i am studing python from apna college"
print(str.replace("o","a"))

#find
str  = "i am studing python from apna college"
print(str.find("s"))

#count
str  = "i am studing python from apna college"
print(str.count("from"))


#practice
name = input("enter your name")
print("lenth of your name",len(name))

str = "i am the $ symbol $ 999.7"
print(str.count("$"))