class Solution(object):
    def minimumBuckets(self, hamsters):
        buckets = 0
        last_bucket = -2
        n = len(hamsters)

        for i in range(n):
            if hamsters[i] != 'H':
                continue

            # A bucket placed to the left already feeds this hamster.
            if last_bucket == i - 1:
                continue

            # Prefer the right, so the bucket may feed another hamster.
            if i + 1 < n and hamsters[i + 1] == '.':
                last_bucket = i + 1
                buckets += 1
            elif i > 0 and hamsters[i - 1] == '.':
                last_bucket = i - 1
                buckets += 1
            else:
                return -1

        return buckets
