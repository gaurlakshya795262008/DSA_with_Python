def find_name(names,target):
    left = 0
    right = len(names)-1

    while left <= right:
        middle = (left+right)//2

        if names[middle] == target:
            return middle

        elif names[middle] < target:
            left = middle + 1

        else:
            right = middle -1

    return -1


people = [
    "Aarav Sharma",
    "Aditya Kulkarni",
    "Ananya Iyer",
    "Arjun Rao",
    "Devansh Malhotra",
    "Harshvardhan Tiwari",
    "Ishita Sen",
    "Kabir Nair",
    "Karan Kapoor",
    "Kavya Menon",
    "Manish Yadav",
    "Meera Pillai",
    "Nandini Bansal",
    "Neha Gupta",
    "Nikhil Choudhary",
    "Pooja Patel",
    "Priya Verma",
    "Riya Chatterjee",
    "Rohan Mehta",
    "Siddharth Joshi",
    "Simran Kaur",
    "Sneha Deshmukh",
    "Tara Bose",
    "Vikram Singh",
    "Yashwant Reddy",
]


while True:
    target_name = input("Enter the Name to find : ")
    if target_name.lower() == "exit":
        print("Search is done!")
        break

    result = find_name(people,target_name)

    if result != -1:
        print(f"{target_name} is found at index : {result}")
    else:
        print("This person is not found")






