# The Task: Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]]
# such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == n (n is an integer).
# The solution set must not contain duplicate triplets.

def threesum(num_array, n):
    num_array.sort()
    result = []

    for i in range(len(num_array) - 2):
        if i > 0 and num_array[i] == num_array[i - 1]:
            continue

        left, right = i + 1, len(num_array) - 1
        while left < right:
            current_sum = num_array[i] + num_array[left] + num_array[right]
            if current_sum == n:
                result.append([num_array[i], num_array[left], num_array[right]])
                while left < right and num_array[left] == num_array[left + 1]:
                    left += 1
                while left < right and num_array[right] == num_array[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif current_sum < n:
                left += 1
            else:
                right -= 1

    return result