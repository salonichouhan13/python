#repeted elements stored only once
collection = {1,2,3,4}
print(collection)
print(type(collection))
print(len(collection))

#collection = {} #empty dict
collection = set() #empty set 
print(type(collection))


#sets merthods 
# set.add(el) adds an element

collection = set()
collection.add(1)
collection.add(2)
collection.add(3)
print(collection)

#set.remove(el)  remove an el
collection = set()
collection.add(1)
collection.add(2)
collection.remove(2)
print(collection)

#set,clear() empties the set
collection = set()
collection.add(1)
collection.add(2)
collection.add("saloniee")
collection.clear()
print(len(collection)) 

#set.pop removes a random value

collection = {"hello", "saloni", "world", "python"}

print(collection.pop())
print(collection.pop())


#IMP SET METHODS
#1 set.union(set)

set1 = { 2,3,4}
set2 = { 4,5,6}
print(set1.union(set2)) #{2,3,4,5,6}
print(set1)
print(set2)

#set.intersection(set2) = combine common val retun new

set1 = {2,4,6,8}
set2 = {6,8,10}
print(set1.intersection(set2)) #{8,6}