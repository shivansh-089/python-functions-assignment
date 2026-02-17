def greet_student(name):
    return f"Hello, {name}!"

def calculate_grade(score):
    num_subjects=len(score)
    average_score=sum(score)/num_subjects
    return num_subjects, average_score

def results(average_score):
    return "Pass" if average_score >= 50 else "Fail"

def main():
    student_name = input("Enter the student's name: ")
    scores = [int(x) for x in input("Enter scores separated by spaces: ").split()]
    
    greeting = greet_student(student_name)
    num_subjects, average_score = calculate_grade(scores)
    result = results(average_score)
    
    print(greeting)
    print(f"Number of subjects: {num_subjects}")
    print(f"Average score: {average_score:.2f}")
    print(f"Result: {result}")

main()
