#two pointer technique

def magicFind(value,target):
    left = 0
    right = len(value)-1


    while left < right:
        total = value[left] + value[right]
        if total == target:
            return [value[left],value[right]]

        elif total > target:
            right -= 1

        else:
            left += 1

    return []

#here number must be sorted
marks = [1,2,3,4,5,6,7,8,9]

result = magicFind(marks,71)
print(result)













