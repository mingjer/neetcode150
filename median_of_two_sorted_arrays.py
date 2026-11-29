# 4. Median of Two Sorted Arrays

# nums1 = [1, 3]
# nums2 = [2]
# ans = 2.0

nums1 = [1, 2]
nums2 = [3, 4]
ans = 2.5

A, B = nums1, nums2
total = len(nums1) + len(nums2)
half = total // 2

if len(A) > len(B):
    A, B = B, A

l, r = 0, len(A) - 1

while True:
    i = (l + r) // 2
    j = half - i - 2

    Aleft = A[i] if i >= 0 else float("-inf")
    Aright = A[i + 1] if i + 1 < len(A) else float("inf")
    Bleft = B[j] if j >= 0 else float("-inf")
    Bright = B[j + 1] if j + 1 < len(B) else float("inf")

    if Aleft <= Bright and Bleft <= Aright:
        if total % 2:
            print(ans == min(Aright, Bright))
            break
        print(ans == (max(Aleft, Bleft) + min(Aright, Bright)) / 2)
        break
    elif Aleft > Bright:
        r = i - 1
    else:
        l = i + 1