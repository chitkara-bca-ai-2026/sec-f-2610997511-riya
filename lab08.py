
student_name1 = input("Enter name: ")
roll_no = int(input("Roll no: "))

sub1 = float(input("ENTER SUB 1 MARKS: "))
sub2 = float(input("ENTER SUB 2 MARKS: "))
sub3 = float(input("ENTER SUB 3 MARKS: "))
sub4 = float(input("ENTER SUB 4 MARKS: "))
sub5 = float(input("ENTER SUB 5 MARKS: "))

marks = sub1 + sub2 + sub3 + sub4 + sub5

prcntage = (marks / 500) * 100

if sub1 < 0 or sub1 > 100 or sub2 < 0 or sub2 > 100 or sub3 < 0 or sub3 > 100 or sub4 < 0 or sub4 > 100 or sub5 < 0 or sub5 > 100:
    result = "ERROR"

elif sub1 < 40 or sub2 < 40 or sub3 < 40 or sub4 < 40 or sub5 < 40:
    result = "Failed in subject"

else:
    result = "PASSED"

if result == "ERROR":
    Grade = "N/A"
    Remark = "Invalid Marks"

elif result == "Failed in subject":
    Grade = "F"
    Remark = "Fail"

elif prcntage >= 90:
    Grade = "O"
    Remark = "Outstanding"

elif prcntage >= 80:
    Grade = "A"
    Remark = "Excellent"

elif prcntage >= 70:
    Grade = "B"
    Remark = "Very Good"

elif prcntage >= 60:
    Grade = "C"
    Remark = "Good"

elif prcntage >= 50:
    Grade = "D"
    Remark = "Needs Improvement"

elif prcntage >= 40:
    Grade = "E"
    Remark = "Pass"

else:
    Grade = "F"
    Remark = "Fail"


print("=======================================")
print("       SCHOOL RESULT PROCESSING")
print("=======================================")

print("Student Name :", student_name1)
print("Roll Number  :", roll_no)

print("---------------------------------------")
print("          STUDENT REPORT CARD")
print("---------------------------------------")

print(f"Total Marks : {marks:.2f}/500")
print(f"Percentage  : {prcntage:.2f}%")
print(f"Result      : {result}")
print(f"Grade       : {Grade}")
print(f"Remarks     : {Remark}")

print("=======================================")
