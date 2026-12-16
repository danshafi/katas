# Write a function called grade_report that takes a score 
# out of 100 and returns a letter grade, 
# using the following bands:

# 90 and above: 'A'
# 80 to 89: 'B'
# 70 to 79: 'C'
# 60 to 69: 'D'
# below 60: 'F'

def grade_report(score):
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        return "not a number"
    
    if score < 0 or score > 100:
        return "score must be between 0 and 100"

    if score >= 90 or <= 100:
        return "A"

    if score >=80 or <=89:
        return "B"
    
    if score >=70 or <79:
        return "C"

    if score <= 60 or 69: 
        return "D"

def test_input_is_not_below_0_or_over_100():
    assert grade_report(500) == "score must be between 0 and 100"
    assert grade_report(-44) == "score must be between 0 and 100"

def test_input_is_actually_a_number():
    assert grade_report("50") == "not a number"
    assert grade_report(None) == "not a number"
