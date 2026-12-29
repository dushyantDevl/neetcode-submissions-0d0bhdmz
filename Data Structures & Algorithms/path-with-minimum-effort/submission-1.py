class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS, COLS = len(heights), len(heights[0])
        directions = ((-1,0), (0,1), (1,0), (0,-1)) # (up, right, down, left)

        minHeap = [(0,0,0)] # # source destination = 0 and its coordinates in heights grid

        ## similar to minDist list in Dijkstra, here we'll use it for min effort 
        ## (kind of like visited list for weightless graphs but here its weighted)
        minEffortMapping = [[float('inf')]*COLS for _ in range(ROWS)]
        minEffortMapping[0][0] = 0

        while minHeap:
            diff, row, col = heapq.heappop(minHeap)

            ## destination reached, since this is where we got the minimum effort position bcoz we're storing
            ## these in minHeap, so there's no chance of another route coming up with even lower effort
            ## (it'd be either equal to this diff or greater, so no point in doing whole traversal)
            if row == ROWS-1 and col == COLS-1:
                return diff

            for dr,dc in directions:
                rdr, cdc = row+dr, col+dc

                # valid cell
                if 0 <= rdr < ROWS and 0 <= cdc < COLS:
                    newDiffMax = max(abs(heights[row][col] - heights[rdr][cdc]), diff)
                    
                    # min. effort found for the route (row,col) to (rdr, cdc)
                    if newDiffMax < minEffortMapping[rdr][cdc]:
                        minEffortMapping[rdr][cdc] = newDiffMax
                        heapq.heappush(minHeap, (newDiffMax, rdr, cdc))

        return 0 # unreachable
