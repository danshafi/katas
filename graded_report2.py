# Write a function called grade_report that takes a score 
# out of 100 and returns a letter grade, 
# using the following bands:

# 90 and above: 'A'
# 80 to 89: 'B'
# 70 to 79: 'C'
# 60 to 69: 'D'
# below 60: 'F'

def grade_report(score):
    if isinstance(score, bool) or not isinstance(score, (int)):
        return "not a whole number"
    
    if score < 0 or score > 100:
        return "score must be between 0 and 100"

    if score >= 90 and score <= 100:
        return "A"

    if score >= 80:
        return "B"
    
    if score >= 70:
        return "C"

    if score >= 60:
        return "D"

    if score < 60:
        return "F"

# TESTING 

def test_input_is_not_below_0_or_over_100():
    assert grade_report(500) == "score must be between 0 and 100"
    assert grade_report(-44) == "score must be between 0 and 100"

def test_input_is_actually_a_number():
    assert grade_report("50") == "not a whole number"
    assert grade_report(None) == "not a whole number"
    assert grade_report([]) == "not a whole number"
    assert grade_report("billy") == "not a whole number"
    assert grade_report(10.5) == "not a whole number"

def test_score_of_90_and_above_returns_a():
    assert grade_report(90) == 'A'
    assert grade_report(100) == 'A'
    assert grade_report(96) == 'A'

def test_score_of_80_and_above_returns_b():
   assert grade_report(80) == 'B'
   assert grade_report(85) == 'B'
   assert grade_report(89) == 'B'

def test_score_of_70_and_above_returns_c():
   assert grade_report(70) == 'C'
   assert grade_report(75) == 'C'
   assert grade_report(79) == 'C'

def test_score_of_60_and_above_returns_d():
   assert grade_report(60) == 'D'
   assert grade_report(65) == 'D'
   assert grade_report(69) == 'D'

def test_score_below_60_returns_f():
   assert grade_report(10) == 'F'
   assert grade_report(59) == 'F'
   assert grade_report(1) == 'F'

# adding note here for next push