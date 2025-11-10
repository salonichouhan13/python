#while loop
#i = 5
#while i >= 1:
#    print(i)
#    i -= 1

#i = 5
#while i <= 1:
 #   print(i)
  #  i += 1


#q1
i = 1
while i <= 100:
    print(i)
    i += 1


#q2
i = 100
while i >= 1:
    print(i)
    i -= 1

#q3
i = 1
while i <= 10:
    print(i*3)
    i += 1


#q4
n = int(input("enter number :"))
i = 1
while i <= 10:
    print(n*i)
    i += 1

#q5
nums = [1 ,4,9 ,16 ,25 ,36 ,49 ,64 ,81 ,100]

idx = 0
while idx < len(nums):
    print(nums[idx]) #nums[0] , nums[1].....
    idx += 1

#5
nums = (1 ,4,9 ,16 ,25 ,36 ,49 ,64 ,81 ,100,)

x = 36

i = 0
while i < len(nums):
    if(nums[i] == x):
        print("found at idx", i)
        break
    else:
        print("finding..")
        i += 1