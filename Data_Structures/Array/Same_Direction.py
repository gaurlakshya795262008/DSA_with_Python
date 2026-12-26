# If the details are same - Right would move and left would stay fixed and would have no change
# If the details are different - left would go forward and the new spot of would be copied in left 

#WORKS FOR ONLY CONSECUTIVE Duplicate Values

def sameDirSearch(detail):

    left = 0
    for right in range(1,len(detail)):
        if detail[right] != detail[left]:
            left = left + 1
            detail[left] = detail[right]

    return left + 1

info = ["Python","Python","Java","Java","JavaScript","C",]
count = sameDirSearch(info)
print(info[:count])







