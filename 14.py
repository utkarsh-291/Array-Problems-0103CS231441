# 14. Find Intersection of Two Arrays: Find the common elements between two arrays.

# 0103CS231441

def intersection(arr1, arr2):
    res = []

    for x in arr1:
        if x in arr2:
            res.append(x)

    return res

print(intersection([1, 2, 3, 4], [3, 4, 5]))