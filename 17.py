# 17. Find the Leader Elements: An element is a leader if it is greater than all elements to its right.

# 0103CS231441

def leaderElement(arr):
    leaders = [arr[len(arr) - 1]]
    maximumInRight = arr[len(arr) - 1]

    for i in range(len(arr)-2, -1, -1):
        if arr[i] > maximumInRight:
            maximumInRight = arr[i]
            leaders.append(arr[i])

    leaders.reverse()
    return leaders
        
print(leaderElement([16, 28, 4, 2, 5, 2]))