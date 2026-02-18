# 28. Sort an Array of 0s, 1s, and 2s: Sort an array consisting of only 0s, 1s, and 2s.

# 0103CS231441

def sort012(arr):
    n = len(arr)
    cnt0 = cnt1 = cnt2 = 0
    for el in arr:
        if el == 0:
            cnt0+= 1
        elif el == 1:
            cnt1 += 1
        else:
            cnt2 += 1
    return [0]*cnt0 + [1]*cnt1 + [2]*cnt2

arr = [1, 0, 0, 1, 2, 0, 1]
print(sort012(arr))