name = input ("Enter Student name : ")
maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))
if ( maths < 0 or maths > 100 or
    science < 0 or science > 100 or
    english < 0 or english > 100):
    print("Invalid marks entered")
else:
    total = maths + science + english
    percentage = total / 3
    if maths < 40 or science < 40 or english < 40:
        status = "FAIL"
    else:
        status = "PASS"
    print("Student Name:", name)
    print("Total Marks:", total)
    print("Percentage: {:.2f}".format(percentage))
    print("Status:", status)
    if status == "PASS":
        if percentage >= 75:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        else:
            grade = "C"
        print("Grade:", grade)