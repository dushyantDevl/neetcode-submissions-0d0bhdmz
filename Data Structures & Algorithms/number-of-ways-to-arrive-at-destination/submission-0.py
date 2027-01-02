MOD = 10**9 + 7
class Solution:
    def countPaths(self, n: int, roads: List[List[int]]) -> int:
        adjList = {i:[] for i in range(n)}
        
        for u, v, time in roads:
            adjList[u].append((v, time))
            adjList[v].append((u, time))

        minHeap, minTime, ways = [(0,0)], [float('inf')]*n, [0]*n
        minTime[0], ways[0] = 0, 1

        while minHeap:
            currTime, node = heapq.heappop(minHeap)

            for toNode, inTime in adjList[node]:
                totalTimeTaken = currTime + inTime
                
                ## came with shortest time (for the first time) at the moment so update the no. of ways
                ## to reach toNode and min. time
                if totalTimeTaken < minTime[toNode]:
                    minTime[toNode] = totalTimeTaken
                    ways[toNode] = ways[node]
                    heapq.heappush(minHeap, (totalTimeTaken, toNode))
                elif totalTimeTaken == minTime[toNode]: # came with same min. time again
                    ## increase the no. of ways bcoz the 'via' node itself has more than 1 ways to reach it
                    ## so have to add that also  
                    ways[toNode] = (ways[toNode] + ways[node]) % MOD

        return ways[n-1] % MOD