def sum_digits(number):
    total = 0

    # convert the number to a string 
    num_to_s = str(number)

    # now looping over string as Python does not let you loop over numbers
    for n in num_to_s:
        # we are checking if the string is a number 0-9
        if n.isnumeric():
            # if this is true, we are converting that element (n) back to a integer
            s_to_num = int(n)
            # we then total up the number
            total = total + s_to_num

    return total

print(sum_digits(99))
print(sum_digits(10.5))

