# 24. Rearrange Array Alternately: Rearrange an array such that elements alternate between the largest and smallest.

# 0103CS231441

def rearrange(arr):
    arr.sort()

    n = len(arr)
    l, r = 0, n-1
    res = []

    while(l <= r):
        if l != r:
            res.append(arr[l])
            res.append(arr[r])
        else :
            res.append(arr[l])
        l += 1
        r -= 1
    return res

print(rearrange([1,2,3,4,5,6]))