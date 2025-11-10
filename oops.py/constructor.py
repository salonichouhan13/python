#default
class Student:
    def __init__(self):
        pass

#paramaterized

class Student:
    def __init__(self,name,marks):
        self.name =  name
        self.marks = marks
        print("adding new student")

s1 = Student("saloniee",98)
print(s1.name,s1.marks)

        