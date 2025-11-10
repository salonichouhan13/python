movies = []
mov1 = input("enter first movie:")
mov2 = input("enter second movie:")
mov3 = input("enter third movie:")

movies.append(mov1)
movies.append(mov2)
movies.append(mov3)

print(movies)


list1 = [1,2,1]
list2 = [1,2,3]
         
copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1):
    print("palindrome")
else:
    print("not palindrome")