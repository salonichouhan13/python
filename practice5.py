#waf to print the len of list(list is the param)
cities = ["indore", "mumbai" , "bhopal","delhi","khargone"]
heroes = ["ironman", "spiderman","thor","captain america"]
def print_len(list):
    print(len(list))

print_len(cities)
print_len(heroes)

#waf to print the el of a list in single line(list is the param)

heroes = ["ironman", "spiderman","thor","captain america"]
def print_list(list):
    for item in list:
        print(item ,end=" ")

print_list(heroes)


#waf to find fact of n (n is the param)

#n = 5
#fact = 1
#for i in range(1,n*1):
 #   fact *= i
 #   print(fact)

def cal_fact(n):
    fact = 1
    for i in range(1 , n+1):
        fact *= i
        print(fact)


cal_fact(8)


#waf to covert USD to INR
def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val, "USD=", inr_val,"INR")

converter(80)