# 70. Climbing Stairs

# You are climbing a staircase. It takes n steps to reach the top.
# Each time you can either climb 1 or 2 steps. 
# In how many distinct ways can you climb to the top?

n = 2
ans = 2

n = 3
ans = 3

# n = 45

# path = {}

# def dfs(n):
#     if n in path:
#         return path[n]
#     if n <= 0:
#         return
#     if n == 1:
#         return 1
#     if n == 2:
#         return 2
    
#     path[n] = dfs(n - 1) + dfs(n - 2)

#     return dfs(n - 1) + dfs(n - 2)
n = 45

# dp
dp = [0] * (n + 1)
dp[n] = 1
dp[n - 1] = 1

for i in range(n - 2, -1, -1):
    dp[i] = dp[i + 1]+ dp[i + 2]

print(dp[0])