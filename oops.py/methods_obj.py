#metods are the functions that belong to object
#creating class
#class Student:
 #   def __init__(self,fullname):
 #       self.name = fullname
#method
#def hello(self):
 #   print("hello",self.name)

#class Student:
 #   def __init__(self,fullname,marks):
  #      self.fullname = fullname
   #     self.marks = marks
    #def welcome(self):
     #   print("welcome",self.fullname)
    #def get_marks(self):
     #   return self.marks
    
#s1 = Student("saloniee",98)
#s1.welcome()
#print(s1.fullname,s1.marks)
#print(s1.get_marks)
class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
            sum = 0
            for val in self.marks:
                sum += val
            print("hello",self.name,"your avg score is:",sum/3)


s1 = Student("saloniee",[98,99,97])
s1.get_avg()

        