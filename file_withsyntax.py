with open("demo.txt","r") as f:
    data = f.read()
    print(data)
#jb with ke sath file open krte hai to file close krne ki jarurat nhi hoti 

with open("demo.txt","w") as f:
    f.write("new data")