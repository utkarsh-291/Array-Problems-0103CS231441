# 30. Product of Array Except Self
# Given an array, return a new array where each element is the product of all elements except itself.
# Do not use division.

# Input: [1,2,3,4]
# Output: [24,12,8,6]

# 0103CS231441

def productExceptSelf(arr):
    n = len(arr)
    res = []

    for x in arr:
        mul = 1
        for y in arr:
            if y != x :
                mul *= y
        res.append(mul)
    return res

arr = [1, 2, 3, 4]
print(productExceptSelf(arr))