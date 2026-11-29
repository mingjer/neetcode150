# 97. Interleaving String

# s1 = "aabcc"
# s2 = "dbbca"
# s3 = "aadbbcbcac"
# ans = True

s1 = "aabcc"
s2 = "dbbca"
s3 = "aadbbbaccc"
ans = False

# s1 = ""
# s2 = ""
# s3 = ""
# ans = True

# if len(s1) + len(s2) != len(s3):
#     print(ans == False)

# m = len(s1), n = len(s2)
# region backtracking, T = 2^(m + n), S = (m + 2)

# def dfs(i, j):
#     # used all char
#     if i == len(s1) and j == len(s2):
#         return True
    
#     # choose char from s1
#     if i < len(s1) and s3[i + j] == s1[i] and dfs(i + 1, j):
#         return True
#     # choose char from s2
#     if j < len(s2) and s3[i + j] == s2[j] and dfs(i, j + 1):
#         return True
    
#     return False

# print(dfs(0, 0) == ans)
#endregion

#region caching (top-down), T = O(m * n), S = O(m * n)
#  cache = {}

# def dfs(i, j):
#     if i == len(s1) and j == len(s2):
#         return True
#     if (i, j) in dp:
#         return cache[(i, j)]

#     if i < len(s1) and s3[i + j] == s1[i] and dfs(i + 1, j):
#         return True
#     if j < len(s2) and s3[i + j] == s2[j] and dfs(i, j + 1):
#         return True
    
#     cache[(i, j)] = False
#     return False
# print(dfs(0, 0) == ans)
#endregion

#region dp (bottom-up), T = O(m * n), S = O(n)
dp = [[False] * (len(s2) + 1) for _ in range(len(s1) + 1)]
dp[len(s1)][len(s2)]= True

for i in range(len(s1), -1, -1):
    for j in range(len(s2), -1, -1):
        if i < len(s1) and s3[i + j] == s1[i] and dp[i + 1][j]:
            dp[i][j] = True
        if j < len(s2) and s3[i + j] == s2[j] and dp[i][j + 1]:
            dp[i][j] = True
print(dp[0][0] == ans)
#endregion