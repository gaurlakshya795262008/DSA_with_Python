from collections import deque

Queue = deque()

Queue.append("Doreamon")
Queue.append("Shinchan")
Queue.append("Oggy")
Queue.append("Nobita")

print(Queue)

first_item_filled = Queue.popleft()
print(first_item_filled)
print(Queue)










