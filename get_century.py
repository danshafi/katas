def get_century(year):
    century = (year - 1) // 100 + 1
    
    last_digit = century % 10
    last_two_digits = century % 100

    if last_two_digits in (11, 12, 13):
        suffix = "th"
    elif last_digit == 1:
        suffix = "st"
    elif last_digit == 2:
        suffix = "nd"
    elif last_digit == 3:
        suffix = "rd"
    else:
        suffix = "th"

    return f"{century}{suffix}"

print(get_century(1999))
print(get_century(2004))
print(get_century(1877))
print(get_century(2289))

# TESTING

def test_input_is_actually_a_number():
    assert get_century("50") == "NaN"
    assert get_century(None) == "NaN"
    assert get_century([]) == "NaN"
    assert get_century("billy") == "NaN"
    assert get_century(10.5) == "NaN"

def test_input_is_not_over_9999_and_not_below_0():
     assert get_century(-4343) == "not an applicable century"
     assert get_century(10000) == "not an applicable century"
     assert get_century(3443443) == "not an applicable century"


def test_if_input_of_1999_returns_20th():
     assert get_century(1999) == "20th"