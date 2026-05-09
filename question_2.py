# Q2. Develop a grading system where marks of five subjects are entered by the user. The program should calculate percentage, assign grades using nested if-else conditions, and identify whether the student qualifies for a scholarship.
# Function to calculate percentage and grade
def calculate_grade(marks):
    total_marks = sum(marks)
    percentage = (total_marks / 500) * 100

    if percentage >= 90:
        grade = 'A'
    elif percentage >= 80:
        grade = 'B'
    elif percentage >= 70:
        grade = 'C'
    elif percentage >= 60:
        grade = 'D'
    else:
        grade = 'F'

    return percentage, grade
# Function to check scholarship eligibility
def check_scholarship(percentage):
    if percentage >= 85:
        return "Eligible for scholarship"
    else:
        return "Not eligible for scholarship"       
# Main program
marks = []
for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)
percentage, grade = calculate_grade(marks)
scholarship_status = check_scholarship(percentage)
print(f"Percentage: {percentage:.2f}%")
print(f"Grade: {grade}")
print(scholarship_status)

#--------------------- output:---------------------
# Enter marks for subject 1: 24
# Enter marks for subject 2: 35
# Enter marks for subject 3: 776
# Enter marks for subject 4: 44
# Enter marks for subject 5: 23
# Percentage: 180.40%
# Grade: A
# Eligible for scholarship
