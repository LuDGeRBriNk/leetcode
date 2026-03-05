# The Task: Given an array of integers nums and an integer target
# return the indices of the two numbers such that they add up to the target.

def twosum(num_array, target):
    seen = {}
    
    for i, n in enumerate(num_array):
        complement = target - n

        if complement in seen:
            return [i, seen[complement]]
        
        seen[n] = i

    return False




num_array = [2, 12, 7, 15]
target = 9

print(twosum(num_array, target))