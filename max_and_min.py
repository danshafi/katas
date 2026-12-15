#defining a function (name nc_max) and passing in a parameter (numbers) which takes in a list of integers 
def nc_max(numbers):
    if not numbers:
        return 0
    #creating a variable (max_num) which uses the max method for your parameter
    max_num = max(numbers)
    #slam dunking the biggest number into the max_num variable and returning it 
    return max_num

def nc_min(numbers):
    min_num = min(numbers)
    return min_num

#invoking, giving it an argument which is a list of numbers
print(nc_max([1,2]))
print(nc_min([1,2]))
print(nc_max([]))