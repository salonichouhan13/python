#a built in data type that lets us created immutable sequence of values

tup = (2,2)
print(type(tup))
print(tup)

#tuple methods

#tup.index(ele) , returnce index of first occurrence

tup = (2,3,5,6,7)
print(tup.index(5))

#tup.count(ele) count total accurrence

tuple = (2,3,4,5,4,6,7,8)
print(tuple.count(4))