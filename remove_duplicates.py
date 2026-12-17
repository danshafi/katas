def remove_duplicates(numbers):

    if not isinstance(numbers, list):
        return "Numbers is not a list. This function only accepts lists"

    if len(numbers) < 2:
        return "The Numbers list length must be greater than 1"    

    # create an empty list that we will use to return from this function
    unique_nums = []

    # we sorted out the list, not necessary but good for readability
    numbers.sort()

    # we are now looping over the numbers list (which we pass in as an argument)
    for n in numbers:
        # if the element we are currently on IS NOT in the unique_nums list
        if n not in unique_nums:
            # add that number to the list
            unique_nums.append(n)
    
    return unique_nums

print(remove_duplicates([1, 2, 2, 3, 1, 4]))
print(remove_duplicates([1, 10, 9, 9, 8, 9, 9]))
print(remove_duplicates(1345))
print(remove_duplicates([1]))

# TESTING

def test_if_numbers_is_a_list():
    assert remove_duplicates(1234) == "Numbers is not a list. This function only accepts lists"
    assert remove_duplicates("abc") == "Numbers is not a list. This function only accepts lists"

def test_if_numbers_has_a_length_greater_than_1():
    assert remove_duplicates([1]) == "The Numbers list length must be greater than 1"

def test_removes_duplicates_and_sorts():
    assert remove_duplicates([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]
    assert remove_duplicates([1, 10, 9, 9, 8, 9, 9]) == [1, 8, 9, 10]

def test_minimum_valid_length_of_two():
    assert remove_duplicates([5, 5]) == [5]
    assert remove_duplicates([7, 2]) == [2, 7]

def test_empty_list_returns_length_message():
    assert remove_duplicates([]) == "The Numbers list length must be greater than 1"

def test_negative_numbers_and_zeros():
    assert remove_duplicates([0, -1, 0, -1, 2]) == [-1, 0, 2]