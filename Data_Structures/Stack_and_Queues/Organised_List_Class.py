class Stack :
    def __init__(self):
        self.items = []

    def push(self,item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        return f"Stack Items in order of Top to Bottom : {self.items[::-1]}"

container1 = Stack()

# print(container1.display())

container1.push("CodePy")
container1.push("Python")
container1.push("Agentic AI")
container1.push(True)
container1.push(f"Score is : {99}")
# print(container1.display())

container1.pop()
# print(container1.display())


# print(container1.peek())
# print(container1.is_empty())

print(container1.size())
print(container1.display())









