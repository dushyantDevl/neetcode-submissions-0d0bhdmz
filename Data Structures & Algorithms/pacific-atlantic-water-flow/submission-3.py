'''
Memoizing forward DFS on a general graph/grid has a subtle catch: cycles and shared paths.

If you cache memo[(r, c)] while (r, c) is still active on the current recursion stack (for example, on a flat plateau where two equal-height neighbors A and B call each other), caching too early can store an incomplete answer before a branch finishes exploring.

How to Memoize Forward DFS Safely
1. Track an active visiting set (recursion stack) separately from memo:
    - If (r, c) is in visiting, we hit a cycle on the current path—return (False, False) for this branch so it doesn't loop forever.
    - Once all neighbors of (r, c) finish returning (canPac, canAtl), combine them and store (canPac, canAtl) in memo[(r, c)].
2. Watch out for partial/cyclic results: If a cell's result depended on a cycle and no other path from that cell reached an ocean, be careful not to permanently poison memo with a truncated answer—or even cleaner, only memoize cells once their outgoing paths have been fully resolved without hitting an unresolved cycle, or use reverse-DFS from the oceans when you want unconditional $O(M \cdot N)$ without cycle subtleties.
'''

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        memo = {}  # (r, c) -> (reaches_pacific, reaches_atlantic)

        def dfs(r, c, visiting):
            if (r, c) in memo:
                return memo[(r, c)]
            if (r, c) in visiting:
                return (False, False)

            visiting.add((r, c))
            can_pac = False
            can_atl = False
            hit_cycle = False

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if nr < 0 or nc < 0:
                    can_pac = True
                elif nr >= ROWS or nc >= COLS:
                    can_atl = True
                elif heights[nr][nc] <= heights[r][c]:
                    if (nr, nc) in visiting:
                        hit_cycle = True
                        continue
                    sub_pac, sub_atl = dfs(nr, nc, visiting)
                    can_pac = can_pac or sub_pac
                    can_atl = can_atl or sub_atl

            visiting.remove((r, c))

            # Only cache when not cut short by an active cycle, or when both oceans are already found
            if not hit_cycle or (can_pac and can_atl):
                memo[(r, c)] = (can_pac, can_atl)

            return (can_pac, can_atl)

        res = []
        for r in range(ROWS):
            for c in range(COLS):
                pac_ok, atl_ok = dfs(r, c, set())
                if pac_ok and atl_ok:
                    res.append([r, c])

        return res