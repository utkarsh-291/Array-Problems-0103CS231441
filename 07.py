# 7. Rotate Array by k Positions: Rotate the array to the right by k positions.

# 0103CS231441

def bruteForce(ls, k):

    for _ in range(k):
        ls.insert(0, ls.pop())

    return ls  

def optimized(ls, k):
    n = len(ls)
    k = k % n

    def reverse(l, r):
        while l < r:
            ls[l], ls[r] = ls[r], ls[l]
            l += 1
            r -= 1

    reverse(0, n-1)
    reverse(0, k-1)
    reverse(k, n-1)

    return ls

ls = [1, 2, 9, 4, 5, 2]
k = 7
print(optimized(ls, k))