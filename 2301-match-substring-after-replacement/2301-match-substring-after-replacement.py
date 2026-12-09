class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        if len(sub) > len(s):
            return False

        # For each source character, collect its permitted replacements.
        replacements = {}
        for old, new in mappings:
            replacements.setdefault(old, set()).add(new)

        # masks[c] marks pattern positions that can match c.
        masks = {}
        for i, char in enumerate(sub):
            bit = 1 << i
            masks[char] = masks.get(char, 0) | bit
            for new in replacements.get(char, ()):
                masks[new] = masks.get(new, 0) | bit

        matches = 0
        target = 1 << (len(sub) - 1)

        for char in s:
            # Advance partial matches and start a new match.
            matches = ((matches << 1) | 1) & masks.get(char, 0)
            if matches & target:
                return True

        return False
