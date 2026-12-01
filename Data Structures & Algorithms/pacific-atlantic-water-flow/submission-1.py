class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [(-1,0), (0,1), (1,0), (0,-1)] # [up, right, down, left]

        toOceanMap = {"inPacific":set(), "inAtlantic":set()}

        def dfs(currR, currC, ogR, ogC, visited):
            visited.add((currR,currC))

            for dr,dc in directions:
                rdr, cdc = currR+dr, currC+dc
                
                if rdr < 0 or cdc < 0:
                    toOceanMap["inPacific"].add((ogR,ogC))
                if rdr >= ROWS or cdc >= COLS:
                    toOceanMap["inAtlantic"].add((ogR,ogC))

                if (0 <= rdr < ROWS and 0 <= cdc < COLS and
                    (rdr,cdc) not in visited and
                    heights[rdr][cdc] <= heights[currR][currC]
                ):
                    dfs(rdr, cdc, ogR, ogC, visited)

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, r, c, set())

        both = toOceanMap["inPacific"] & toOceanMap["inAtlantic"]
        return [[r, c] for r, c in both]