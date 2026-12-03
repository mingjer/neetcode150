# 253. Meeting Rooms II

intervals = [[0, 30], [5, 10], [15, 20]]
ans = 2

# intervals = [[7, 10], [2, 4]]
# ans = 1

intervals = [[9, 10], [4, 9], [4, 17]]
ans = 2

intervals.sort(key = lambda x: x[0])

# start = [i[0] for i in intervals]
# end = [i[1] for i in intervals]

# res, count = 0, 0
# s, e = 0, 0

# while s < len(start):
#     if start[s] < end[e]:
#         s += 1
#         count += 1
#     else:
#         e += 1
#         count -= 1
#     res = max(res, count)

# print(res == ans)

# using heap
import heapq

res = []
heapq.heappush(res, intervals[0][1])

for i in intervals[1: ]:
    if res[0] <= i[0]:
        heapq.heappop(res)

    heapq.heappush(res, i[1])

print(len(res) == ans)