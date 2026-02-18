# 18. Move Zeroes to End: Move all zeroes in an array to the end while maintaining the order of non-zero elements.

# 0103CS231441

def moveZeros(arr):
    
    index = 0

    for i in range(0, len(arr)):
        if arr[i] != 0:
            arr[index] = arr[i]
            index += 1

    while index < len(arr):
        arr[index] = 0
        index += 1

    return arr

print(moveZeros([0, 1,0, 4, 2]))