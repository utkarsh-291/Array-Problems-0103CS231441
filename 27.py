# 27. Find the First Missing Positive: Find the smallest positive integer missing in the array.

# 0103CS231441

def firstMissingPositive(arr):
    positives = set()

    for x in arr:
        if x > 0:
            positives.add(x)
        
    i = 1
    while True:
        if i not in positives:
            return i
        i += 1
    
arr = [5, 2, 1, -3]
print(firstMissingPositive(arr))
