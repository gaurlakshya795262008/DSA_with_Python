import heapq

hostpital = []

heapq.heappush(hostpital,(3,"Broken Finger"))
heapq.heappush(hostpital,(1,"Heart Attack"))
heapq.heappush(hostpital,(2,"Fracture"))

print(heapq.heappop(hostpital))
print(heapq.heappop(hostpital))
print(heapq.heappop(hostpital))




