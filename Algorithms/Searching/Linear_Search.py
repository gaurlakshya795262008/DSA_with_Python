def linSearch(num : int, target_val : int)->int:
    for val in range(len(num)):
        if num[val] == target_val:
            return f"{target_val} is at {val} index"

    return -1

numbers = [
    45, 12, 89, 3, 67, 24, 91, 8, 56, 32,
    29, 95, 6, 53, 71, 16, 88, 41, 2, 64,
    27, 99, 34, 73, 11, 58, 84, 21, 47, 93,
    17, 59, 98, 30, 72, 44, 87, 25, 63, 6,
    28, 57, 92, 14, 66, 38, 74, 19, 49, 100
]

print(linSearch(numbers,63))



