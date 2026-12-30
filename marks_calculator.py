name  = input("Student name :").strip()
subjects = ["Maths", "Science", "English", "Hindi", "Computer"]
marks = []

for subject in subjects:
    while True:
        value = input(f"{subject}'s marks(0-100) :").strip()
        if value .isdigit() and 0 <= int(value) <= 100:
            marks.append(int(value))
            break
        print("Wrong input! write number only between o to 100.")
total = sum(marks)
max_total = len(subjects) * 100
percentage = total / max_total * 100

if percentage >= 90:
    grade = "A+"
elif percentage >= 75:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 40:
    grade = "C"
else:
    grade = "Fail"

print()
print("Name : ",name)
print("Total : ", total, "/", max_total)
print("Percentage : ", round(percentage, 2), "%")
print("Grade : ", grade)