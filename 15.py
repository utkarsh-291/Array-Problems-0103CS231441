# 15. Find Union of Two Arrays

# 0103CS231441

def union(arr1, arr2):
    res = []

    for x in arr1:
        if x not in res:
            res.append(x)

    for x in arr2:
        if x not in res:
            res.append(x)

    return res

print(union([1, 2, 3, 4], [3, 4, 5]))