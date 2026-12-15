def are_ordered(numbers):
    if not numbers:
        return False

    previous_num = numbers[0]

    for current_num in numbers[1:]:
        if current_num <= previous_num:
            return False
        previous_num = current_num

    return True
        

print(are_ordered([1, 2, 5, 8])) # True
print(are_ordered([4, 3])) # False
print(are_ordered([1, 5, 2, 8])) # False
print(are_ordered([])) # False