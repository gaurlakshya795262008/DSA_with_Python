def binSearch(items : int, target_value : int)->int:
    left = 0
    right = len(items)-1

    while left <= right:

        middle = (left + right)//2

        if items[middle] == target_value:
            return middle

        elif items[middle] < target_value:
            left = middle + 1

        else:
            right = middle - 1

    return -1

data = [1, 3, 5, 7, 9, 12, 14, 17, 20, 25, 28, 32, 39, 45, 56]

print(binSearch(data,322))






