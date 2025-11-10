#used to delete object properties itsilf
# del s1.name
# del s1
class Student:
    def __init__(self,name):
        self.name = name
        print("enter name")
    
s1 = Student("saloniee")
print(s1.name)
    