# 1046. Last Stone Weight

# You are given an array of integers stones where stones[i] is the weight of the ith stone.

# We are playing a game with the stones. 
# On each turn, we choose the heaviest two stones and smash them together. 
# Suppose the heaviest two stones have weights x and y with x <= y. 

# The result of this smash is:

# If x == y, both stones are destroyed, and
# If x != y, the stone of weight x is destroyed, and the stone of weight y has new weight y - x.
# At the end of the game, there is at most one stone left.

# Return the weight of the last remaining stone. If there are no stones left, return 0.

stones = [2, 7, 4, 1, 8, 1]
ans = 1

stones = [1]
ans = 1

import heapq

# since heapq is a min heap, implementing max heap
stones = [-stone for stone in stones] 
heapq.heapify(stones)

# need at least two stones to smash
while len(stones) >= 2:
    i = heapq.heappop(stones)
    j = heapq.heappop(stones)

    if (i - j) != 0:
        heapq.heappush(stones, (i - j))

# covert back to positive weight
print(ans == (-stones[0] if stones else 0))