#Checks everything from starting to end

def find_copy(data):
    for i in range(len(names)): # i = 1
        for j in range(len(names)): # j = 1
            if i != j and names[i] == names[j]:
                return True
        return False

names = ["Aarav", "Priya", "Rohan", "Priya", "Aarav"]
# names = ["Aarav", "Rohan", "Priya"]

result = find_copy(names)

if result == True:
    print("Found a Copy!")
else:
    print("No copy found!")

