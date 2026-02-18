# 8. Find Pair with Given Sum: Find a pair of elements that adds up to a target sum.

# 0103CS231441

def pairSum(arr, target):
    seen = set()

    for num in arr:
        complement = target - num
        if complement in seen:
            return (complement, num)
        seen.add(num)
    return None
    
arr = [2,7,11,15]
print(pairSum(arr, 22))