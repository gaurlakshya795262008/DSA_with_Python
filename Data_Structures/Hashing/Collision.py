import hashlib
meow = hashlib.sha256("luna658@gmail.com".encode()).hexdigest() #hash would be consistent

print(meow)

user = {}

user["luna658@gmail.com"] = "Luna Vela"

hashed = hash("luna658@gmail.com")

print(hashed) #here hash will change everytime

# This is collision
print(hash("oggy@gmail.com"))
print(hash("oggy@gmail.com"))


