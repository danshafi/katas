def check_students(students, month):

    for student in students:
        if student["cohort"] != month:
            return False
    return True

print(check_students([
    {"name": "Ben", "cohort": "October"},
    {"name": "Amanda", "cohort": "April"},
    {"name": "Matt", "cohort": "April"}
  ], "April"))

print(check_students([
    {"name": "Ben", "cohort": "April"},
    {"name": "Amanda", "cohort": "April"},
    {"name": "Matt", "cohort": "April"}
  ], "April"))

print(check_students([
    {"name": "Ben", "cohort": "April"},
    {"name": "Amanda", "cohort": "October"},
    {"name": "Matt", "cohort": "April"}
  ], "April"))