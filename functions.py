
def calc_sum(a , b): #parameter
    return a + b


sum = calc_sum(2,3) #function call (2,3 are arguments)
print(sum)


def print_hello():
    print("hello")

print_hello()  
print_hello() 
print_hello() 

def print_hello():
    print("hello")

output = print_hello()
print(output) #none



# avrg of 3 nums

def calc_avg(a ,b ,c):
    sum = a+b+c
    avg = sum / 3
    print(avg)
    return avg


calc_avg(2,3,4)


def cal_prod(a,b):
    print(a*b)
    return a*b

#cal_prod() #error

def cal_prod(a=2,b=3):
    print(a*b)
    return a*b 

cal_prod() #6