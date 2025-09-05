while True:
    name = input("Enter name of student: ")
    marks = int(input("Enter marks of " + name + " out of 100: "))

    #Checking the number is in range or not
    if marks<0 or marks>100:
        print("invalid input")

    #assigning grade if it is in range
    else:
        if marks < 50:
            grade = "F"
        elif marks >=50 and marks <60:
            grade = "D"
        elif marks >=60 and marks <70:
            grade = "C"
        elif marks >=70 and marks<80:
            grade = "B"
        elif marks >=80 and marks<90:
            grade = "A"
        elif marks >=90 and marks<=100:
            grade = "A*"

        #output of grade
        print(name,"grade is", grade)
        response = input("Do you want to calculate grade of another student? (yes/no)      :")
        if response != "yes":
            break

input("press enter to leave")
