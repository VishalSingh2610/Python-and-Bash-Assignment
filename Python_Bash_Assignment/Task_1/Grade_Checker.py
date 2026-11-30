marks = float(input("Enter Your Marks: "))

if(marks>100 or marks<0):
    print("Please enter valid marks between 0 to 100")

elif(marks>=90):
    print("You Got Grade : A")

elif(marks>=80 and marks<90):
    print("You Got Grade : B")

elif(marks>=70 and marks<80):
    print("You Got Grade : C")

elif(marks>=60 and marks<70):
    print("You Got Grade : D")

else:
    print("You Failed!")

