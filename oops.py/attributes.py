#attributes = data ya variables
#class.attr
#obj.attr
#object = instance

class Student:
    college_name = "ABC college"
    name = "apna college" #class attr
    def __init__(self,name,marks,section):
        self.name = name #obj attr > class attr
        self.marks = marks
        self.section = section
        print("adding new student")

s1 = Student("saloni",98,"csc")
print(s1.name,s1.marks,s1.section)

        