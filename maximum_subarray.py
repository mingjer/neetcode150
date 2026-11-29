# 53. Maximum Subarray

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
ans = 6

nums = [1]
ans = 1

# nums = [5, 4, -1, 7, 8]
# ans = 23


# T = O(n^2)
if len(nums) == 1: print(nums[0] == ans)
else:
    # tmp = 0
    # res = 0

    # for i in range(len(nums)):
    #     tmp = nums[i]
    #     for j in range(i + 1, len(nums)):
    #         tmp += nums[j]
    #         res = max(res, tmp)
    #         print(res)

    # print(res == ans)

    # T = O(n)
    maxSub = nums[0]
    curSum = nums[0]

    for i in range(1, len(nums)):
        # get rid of the negative prefix, cuz we're finding the max subarray
        if curSum < 0:
            curSum = 0
        curSum += nums[i]
        maxSub = max(maxSub, curSum)

    print(maxSub == ans)