

def calculate_average(marks):

    total_marks=marks[0]+marks[1]+marks[2]+marks[3]+marks[4] #adding five marks entered in list
    no_of_subjects=len(marks)     #to find number of subjects calculate the length of marks entered list
    average=total_marks/no_of_subjects
    return average



def get_grade(average):

    if average >= 90:          #if average is above 90% grade is A
        return "A"

    elif 80<=average<=90:      #if average mark is between 80% and 90% grade is B
        return "B"

    elif 70<=average<=80:      #if average mark is between 70% and 80% grade is C
        return "C"

    elif 60<=average<=70:      #if average mark is between 70% and 60% grade is D
        return "D"
    else:                      #if average mark is below 60% grade is F
        return "F"



print("STUDENT GRADE MANAGEMENT SYSTEM")
marks=[]
for i in range(1,6):
    while True:
        try:
            enter_marks=int(input(f"Enter mark {i} : "))

            if 0<=enter_marks<=100:
                marks.append(enter_marks)
                break

            else:
                print("enter mark  between 0 and 100. try again")


        except ValueError:
            print("invalid input, please try again ")


average=calculate_average(marks)
print("average mark : ",average)

grade=get_grade(average)
print("your grade : ",grade)