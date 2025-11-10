info = {
    "key" : "value",
    "name" : "saloni",
    "sgpa" : "6.86"
}
print(info)


info = {
    "name" : "apnacollege",
    "subjects" : ["python" , "c" , "cpp"], #list
    "topics" : ("dictionarry" , "sets") #tuple
}
print(info)

#dictionary methods
 
 #1- mydict.keys() = return all keys

student = {
  "name" : "saloniiee",
  "subjects" : {
   "phy" : 68,
   "chem" : 59,
   "math" : 70
  }
 }

print(student.keys()) 

# mydict.value (return all the values)

student = {
  "name" : "saloniiee",
  "subjects" : {
   "phy" : 68,
   "chem" : 59,
   "math" : 70
  }
 }

print(student.values()) 

#mydict.items (returns all (key,val)pair as tuple)
student = {
  "name" : "saloniiee",
  "subjects" : {
   "phy" : 68,
   "chem" : 59,
   "math" : 70
  }
 }

print(student.items()) 

#mydict.get (return the key acc to value)

student = {
  "name" : "saloniiee",
  "subjects" : {
   "phy" : 68,
   "chem" : 59,
   "math" : 70
  }
 }

#print(student.get["name"]) #error as non existed value add
print(student.get("name")) #give none values

#mydict.update(new dic)=add the specified items to the dic

student = {
  "name" : "saloniiee",
  "subjects" : {
   "phy" : 68,
   "chem" : 59,
   "math" : 70
  }
 }

student.update({"city" : "indore"})

print(student)