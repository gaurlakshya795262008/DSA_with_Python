userId = [
    "david@gmail.com",
    "luna658@gmail.com",
    "xenonlabs1986@gmail.com"
]

def find_user(email):
    for user in userId:
        if user == email:
            return "Login Successfully"
    return "User not found!"


print(find_user("luna658@gmail.com"))










