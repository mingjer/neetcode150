# 207. Course Schedule

# You are given an array prerequisites where prerequisites[i] = [a, b] indicates that you must take course b first if you want to take course a.
# The pair [0, 1], indicates that must take course 1 before taking course 0.
# There are a total of numCourses courses you are required to take, labeled from 0 to numCourses - 1.
# Return true if it is possible to finish all courses, otherwise return false.

numCourses = 2
prerequisites = [[1, 0]]
ans = True

numCourses = 2
prerequisites = [[1, 0], [0, 1]]
ans = False

from collections import defaultdict

preMap = defaultdict(list) # {crs: [pres], crs:[pres]}
visit = set() # detect if there is a cycle

for crs, pre in prerequisites:
    preMap[crs].append(pre)

def dfs(crs):
    # there's a cycle
    if crs in visit:
        return False
    # no prerequisite
    if preMap[crs] == []:
        return True

    # add current course
    visit.add(crs)
    for pre in preMap[crs]:
        # there's a loop
        if not dfs(pre):
            return False
        
    # cur course can be finished
    visit.remove(crs)
    preMap[crs] = []

    return True

res = True
for crs in range(numCourses):
    if not dfs(crs):
        res = False

print(res == ans)