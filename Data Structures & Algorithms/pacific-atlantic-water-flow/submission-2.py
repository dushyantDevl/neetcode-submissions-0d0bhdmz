class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

        ## Instead of asking "Can this cell reach both oceans?" ($M \cdot N$ traversals), 
        ## flip the problem around: "Which cells can each ocean reach if water flows uphill?"

        pac, atl = set(), set()

        def dfs(r, c, visited):
            visited.add((r, c))

            for dr, dc in directions:
                rdr, cdc = r + dr, c + dc
                if (
                    0 <= rdr < ROWS and 0 <= cdc < COLS and
                    (rdr, cdc) not in visited and
                    # flow uphill, so check for greater neighbor value
                    heights[rdr][cdc] >= heights[r][c]
                ):
                    dfs(rdr, cdc, visited)

        # Traverse inward from top & bottom borders
        for c in range(COLS):
            dfs(0, c, pac)
            dfs(ROWS - 1, c, atl)

        # Traverse inward from left & right borders
        for r in range(ROWS):
            dfs(r, 0, pac)
            dfs(r, COLS - 1, atl)

        # Cells reachable by both oceans
        return [[r, c] for r, c in (pac & atl)]