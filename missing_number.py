# === Sloth Bytes Weekly Challenge (02/11/2026) === #

"""Find the Missing Number

Create a function that takes an array of numbers between 1 and 10 (excluding one number) and returns the missing number.
1) The array of numbers will be unsorted (not in order).
2) Only one number will be missing.

This function works by leveraging the fact that only one of the numbers 1-10 is missing.
We know that all of the numbers 1-10 add up to 55 (i.e. 1 + 2 + 3 + ... + 10 = 55).

First we initialize a variable sum = 55.
Then, we iterate through the array, subtracting each number we see from the sum variable we are keeping track of.
When we're done iterating through the array, the value of sum will be equal to the missing number.

This function has a time complexity of O(n), where n is the size of the nums array.
We iterate through nums exactly once, performing a simple constant time subtraction at each stop.
"""


def missing_num(nums):
    sum = 55

    for num in nums:
        sum -= num

    return sum


# === Tests === #

print(
    f"The missing number is {missing_num([1, 2, 3, 4, 6, 7, 8, 9, 10])}"
)  # Expected: 5
print(
    f"The missing number is {missing_num([7, 2, 3, 6, 5, 9, 1, 4, 8])}"
)  # Expected: 10
print(
    f"The missing number is {missing_num([10, 5, 1, 2, 4, 6, 8, 3, 9])}"
)  # Expected: 7
