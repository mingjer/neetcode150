# 210. Course Schedule II

# You are given an array prerequisites where prerequisites[i] = [a, b] indicates that you must take course b first if you want to take course a.
# For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
# There are a total of numCourses courses you are required to take, labeled from 0 to numCourses - 1.
# Return a valid ordering of courses you can take to finish all courses. If there are many valid answers, return any of them. If it's not possible to finish all courses, return an empty array.

# numCourses = 2
# prerequisites = [[1, 0]]
# ans = [0, 1]

numCourses = 4
prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
ans = [0, 2, 1, 3]

# numCourses = 1
# prerequisites = []
# ans = [0]

# Topological Sort
from collections import defaultdict, Counter

preMap = defaultdict(list)
for crs, pre in prerequisites:
    preMap[crs].append(pre)

visit = set() # courses on the current DFS path
done = set() # courses already added to res
res = []

def dfs(crs):
    # there's a cycle
    if crs in visit:
        return False
    # already taken
    if crs in done:
        return True

    # current DFS path
    visit.add(crs)
    for pre in preMap[crs]:
        if not dfs(pre):
            return False
    
    visit.remove(crs) # DFS path done, so remove from the visit set
    done.add(crs) 
    res.append(crs) 

    return True

canFinish = True
for crs in range(numCourses):
    if not dfs(crs):
        canFinish = False

res = res if canFinish else []

print(Counter(res) == Counter(ans))
