class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)
        if n <= 2:
            return n

        # left[i] is the arithmetic run ending at i.
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        # right[i] is the arithmetic run starting at i.
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        answer = 2

        for i in range(n):
            # Replace nums[i] to extend either neighboring run.
            if i > 0:
                answer = max(answer, left[i - 1] + 1)
            if i + 1 < n:
                answer = max(answer, right[i + 1] + 1)

            # Join both sides if an integer midpoint exists.
            if 0 < i < n - 1:
                gap = nums[i + 1] - nums[i - 1]
                if gap % 2 == 0:
                    diff = gap // 2
                    l = 1
                    r = 1

                    # Extend each side only if its difference matches.
                    if i >= 2 and nums[i - 1] - nums[i - 2] == diff:
                        l = left[i - 1]
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == diff:
                        r = right[i + 1]

                    answer = max(answer, l + 1 + r)

        return answer
