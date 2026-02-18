# 4. Find the Second Largest Element

# 0103CS231441

def secondLargest(ls):
    n = len(ls)
    if n < 2:
        return -1
    
    lrg = ls[0]
    slrg = ls[0]

    for el in ls:
        if el > lrg:
            slrg = lrg
            lrg = el
        elif el > slrg and el != lrg :
            slrg = el
    
    if slrg == lrg:
        return -1

    return slrg

ls = [3, 5, 1, 9, 7, 0]
print(f"second largest element : {secondLargest(ls)}")


