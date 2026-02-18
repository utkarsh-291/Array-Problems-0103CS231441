# 3. Find the Sum of Elements

# 0103CS231441

def sumofelements(ls):
    sum = 0
    for el in ls:
        sum += el
    return sum

ls = [3, 5, 1, 9, 7, 0]
print(sumofelements(ls))