def grade_report(score):
    if type(score) is not int:
        return 'NaN'

    if score > 100 or score < 0:
        return 'incorrect score - please choose between 0 and 100'

    if score >= 90 and score <= 100:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    elif score < 60:
        return 'F'

print(grade_report(95))
print(grade_report(82))
print(grade_report(59))
print(grade_report(-5))
print(grade_report(1500))
print(grade_report('A'))
print(grade_report([]))
