light = input("light color : " )

if(light == "red"):
    print("stop")
elif(light == "yellow"):
    print("look")
elif(light == "green"):
    print("go")
else:
    print("light is broken")



marks = input("marks : ")

if(marks >= 90):
    print("A")
elif(marks >= 89 and 90):
    print("B")
elif(marks >= 70 and 80):
    print("C")
else:
    print("D")