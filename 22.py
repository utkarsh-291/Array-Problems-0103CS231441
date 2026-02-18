# 22. Find All Subarrays

# 0103CS231441

def subarrays(arr) :
    res = []
    n = len(arr)

    for i in range(n):
        for j in range(i, n):
            res.append(arr[i:j+1])

    return res

print(subarrays([4, 6, 2]))