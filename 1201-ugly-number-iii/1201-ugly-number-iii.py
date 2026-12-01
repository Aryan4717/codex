class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return x // gcd(x, y) * y

        ab, ac, bc = lcm(a, b), lcm(a, c), lcm(b, c)
        abc = lcm(ab, c)

        left, right = 1, n * min(a, b, c)

        while left < right:
            mid = (left + right) // 2

            # Count multiples, correcting for overlaps.
            count = (mid // a + mid // b + mid // c
                     - mid // ab - mid // ac - mid // bc
                     + mid // abc)

            if count >= n:
                right = mid
            else:
                left = mid + 1

        return left
