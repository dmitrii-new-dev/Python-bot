assignatures = {
    "Maths" : 8,
    "Geography" : 7,
    "Biology": 9,
    "Physical education": 10,
    "Chemistry": 9,
}
print(assignatures)
all_grades = sum(assignatures.values())/ len(assignatures)
print(f"The average grade of all the assignatures = {all_grades}")