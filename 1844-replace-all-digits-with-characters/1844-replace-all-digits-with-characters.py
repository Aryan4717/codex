class Solution(object):
    def replaceDigits(self, s):
        # Convert to a list so individual characters can be replaced.
        chars = list(s)

        # Each odd index contains a digit.
        for i in range(1, len(chars), 2):
            # Shift the preceding letter by the digit's value.
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))

        # Convert the modified characters back into a string.
        return "".join(chars)
