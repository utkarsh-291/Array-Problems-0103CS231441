# 2. Find the Maximum & Minimum Element

# 0103CS231441

def findMinMax(ls):
    n = len(ls)

    mn = ls[0]
    mx = ls[0]

    for el in ls:
        if el < mn: 
            mn = el
        if el > mx:
            mx = el

    print(f"Minimum Element : {mn}")
    print(f"Maximum Element : {mx}")

ls = [3, 5, 1, 9, 7, 0]
findMinMax(ls)