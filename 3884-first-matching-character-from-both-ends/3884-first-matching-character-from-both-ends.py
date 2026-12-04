class Solution(object):
    def firstMatchingIndex(self, s):
        n = len(s)

        # Include the center character for odd-length strings.
        for i in range((n + 1) // 2):
            if s[i] == s[n - i - 1]:
                return i

        return -1
