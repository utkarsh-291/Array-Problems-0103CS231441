# 25. Find Majority Element: Find the element that appears more than n/2 times.

# 0103CS231441

def majorityElement(arr):
    mjrityElem = arr[0]
    cnt = 0

    for x in arr:
        if cnt == 0:
            mjrityElem = x
            cnt = 1
        elif x == mjrityElem:
            cnt += 1
        else:
            cnt -= 1

    if arr.count(mjrityElem) > len(arr) // 2:
        return mjrityElem
    return None

print(majorityElement([2, 2, 1, 3, 2, 2, 1]))