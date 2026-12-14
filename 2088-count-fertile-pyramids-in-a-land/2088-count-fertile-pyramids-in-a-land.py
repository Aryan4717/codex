class Solution(object):
    def countPyramids(self, grid):
        rows, cols = len(grid), len(grid[0])

        def count_in_direction(row_order):
            # Previous stores pyramid heights from the adjacent row.
            previous = [0] * cols
            count = 0

            for r in row_order:
                current = [0] * cols

                for c in range(cols):
                    if grid[r][c] == 0:
                        continue

                    # Every fertile cell can form a height-one pyramid.
                    current[c] = 1

                    if 0 < c < cols - 1:
                        # Extend only as far as all three supporting
                        # positions in the adjacent row allow.
                        current[c] += min(
                            previous[c - 1],
                            previous[c],
                            previous[c + 1]
                        )

                    # Height one is not counted as a valid pyramid.
                    count += current[c] - 1

                previous = current

            return count

        # Each traversal counts one pyramid orientation.
        return (
            count_in_direction(range(rows - 1, -1, -1))
            + count_in_direction(range(rows))
        )
