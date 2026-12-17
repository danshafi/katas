
def get_distinct_letters(string1,string2):
    if not isinstance(string1, str) and not isinstance(string2, str):
        return "This function only accepts strings"

    if len(string1) < 1 and len(string2) <1:
        return "This argument cannot be empty"

    set1 = set(string1)
    set2 = set(string2)

    unique = "".join(sorted(set1 ^ set2))

    return unique

print(get_distinct_letters('hello', 'world'))

def test_if_both_arguments_are_strings():
    assert get_distinct_letters(1234, 30) == "This function only accepts strings"

def test_if_arguments_are_not_empty():
    assert get_distinct_letters("", "") == "This argument cannot be empty"
