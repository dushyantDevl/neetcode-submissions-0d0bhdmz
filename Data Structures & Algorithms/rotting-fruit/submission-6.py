class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(-1,0), (0,1), (1,0), (0,-1)] # [up, right, down, left]
        minTime = 0
        ## Do the traversal via BFS bcoz that travels level wise and it can be used to find
        ## the minimum time bcoz it travels to all neighbor cell at once unlike DFS which 
        ## goes step by step
        q = deque() # (row, col, time): time at which the particular fruit is rotten
        visited = set()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c, minTime))
                    visited.add((r,c))

        time = 0
        while q:
            row, col, time = q.popleft()
            minTime = max(minTime, time)

            for dr,dc in directions:
                rdr, cdc = row+dr, col+dc
                # Check for valid positions only: not out of boundary, not visited, is fresh
                if (
                    0 <= rdr < ROWS and 0 <= cdc < COLS and
                    (rdr,cdc) not in visited and
                    grid[rdr][cdc] == 1
                ):
                    q.append((rdr, cdc, time+1))
                    visited.add((rdr,cdc))

        # Check if fresh oranges left in grid
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r,c) not in visited:
                    return -1
                        
        return minTime

