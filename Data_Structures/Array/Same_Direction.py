def meow(detail):

    left = 0
    for right in range(1,len(detail)):
        if detail[right] != detail[left]:
            left = left + 1
            detail[left] = detail[right]

    return left + 1

info = ["Python","Python","Java","Java","JavaScript","C",]
count = meow(info)
print(info[:count])







