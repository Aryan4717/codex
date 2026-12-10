class Solution(object):
    def arrayChange(self, nums, operations):
        # Map each current value to its position.
        positions = {value: index for index, value in enumerate(nums)}

        for old, new in operations:
            # Remove the old mapping and update the array.
            index = positions.pop(old)
            nums[index] = new

            # Record the new value at the same position.
            positions[new] = index

        return nums
