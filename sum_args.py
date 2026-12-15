def sum_args(*args):
    total = 0

    for num in args:
        total += num

    return total

print(sum_args(1, 2, 3))
print(sum_args(5))
print(sum_args())