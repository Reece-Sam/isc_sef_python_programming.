"""this module is about students grades
with the grades scale below;

90-100 → 'A'
80–89 → 'B'
70–79 → 'C'
60–69 → 'D'
<60 → 'F'   """

def calculate_grades(students_grade):

    grades ={}

    for students, score in students_grade.items():
        #The grades according to their scores
        if score >= 90:
            grades [students] = 'A'
        elif score >= 80:
            grades  [students] = 'B'
        elif score >= 70:
            grades [students] = 'C'
        elif score >= 60:
            grades [students] = 'D'

        else:
            grades [students] = 'F'

    return grades


#Dictionary containing the student names and their grades

students = {
    "Tambe" : 90, 
    "Favour" : 89,
    "Jxck" : 79,
    "Bonisam" : 82, 
    "Isabella" : 70, 
    "Randy" : 69,
    "Mary" : 59,
    "Emmanuel" : 80,
}

students_grade = calculate_grades(students)

print ("students_grade:")
print ("-" * 20)
for students, score  in students.items():
    print (f"{students} : {score}")





