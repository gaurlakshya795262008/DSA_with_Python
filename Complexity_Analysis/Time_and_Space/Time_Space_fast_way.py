def has_fast_duplicate(numbers): #takes more space but Faster!
    seen = set()
    for number in numbers:
        if number in seen:
            return True
        seen.add(number)

    return False

numbers = [10,20,3,40,50,20]

result = has_fast_duplicate(numbers)
if result:
    print("Found a Duplicate")

else:
    print(
        'No Duplicate is found!'
    )







