# 29. Find the Longest Consecutive Sequence: Find the length of the longest consecutive sequence of integers.

# 0103CS231441

def longestConsecutive(arr):
    numSet = set(arr)
    longest = 0

    for num in numSet:
        if num - 1 not in numSet:
            currNum = num
            currLength = 1
        
            while currNum + 1 in numSet:
                currNum += 1
                currLength += 1
            longest = max(longest, currLength)
    return longest

arr = [100, 4, 200, 2, 1, 3]
print(longestConsecutive(arr))