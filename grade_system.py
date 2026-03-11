# Project: student Grade Management
# Developed by: Asara Khatun
# Goal: Data Analysis & Error Handling

def check_grade(marks):
    if marks >= 90: return "A+ (Excellent)"
    elif marks >= 75: return "A (Distinction)"
    elif marks >= 60: return "B ( First class)"
    else: return "C (Keep Improving)"

def main():
    print("---Asara's Data Processor ---")
try:
    student_name = input("Enter student name : ")
    score = float(input("Enter Marks: "))
    result = check_grade(score)
    print(f"\nAnalysis for {student_name} : result is {result}")
except ValueError:
    print("Error: Please enter a valid number for marks. ")
    if __name__ == "_main_ " : main ()
