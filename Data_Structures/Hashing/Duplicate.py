signUps = [
    "david@gmail.com",
    "luna658@gmail.com",
    "xenonlabs1986@gmail.com",
    "luna658@gmail.com",
    "david@gmail.com","david@gmail.com",
    "david@gmail.com",
    "david@gmail.com","david@gmail.com","david@gmail.com",
    "david@gmail.com",
    "luna658@gmail.com",
    "xenonlabs1986@gmail.com",
    "xenonlabs1986@gmail.com",
    "david@gmail.com",
    "xenonlabs1986@gmail.com",
]

def cleaner(emails):
    uniqueValue = [] #O(n) Speed
    seen = set() #O(1) Speed

    for email in emails:
        if email not in seen:
            uniqueValue.append(email)
            seen.add(email)
    return uniqueValue


emailClean = cleaner(signUps)
print(emailClean)








