def nc_range(*args):
    if not args:
        return "There are no arguments"

    for arg in args:
        if type(arg) is not int:
            return "Argument(s) is not an integer(s)"

    if len(args) == 1:
        start = 0
        stop = args[0]
        step = 1
    elif len(args) == 2:
        length, start = args
        step = 1
        stop = start + length
    elif len(args) == 3:
        length, start, step = args
        stop = start + (length * step)
    else:
        return "Too many arguments"

    range_of_nums = []
    for number in range(start, stop, step):
        range_of_nums.append(number)

    return range_of_nums

print(nc_range(5)) # = [0, 1, 2, 3, 4]
print(nc_range(5, 2)) # length and start value
print(nc_range(5, 2, 2)) # length and start and step value

# TESTING

def test_if_a_minimum_argument_of_1_was_passed():
    assert nc_range() == "There are no arguments"

def test_if_argument_is_an_integer():
    assert nc_range("5") == "Argument(s) is not an integer(s)"
    assert nc_range([1,2,3]) == "Argument(s) is not an integer(s)"
    assert nc_range({}) == "Argument(s) is not an integer(s)"
