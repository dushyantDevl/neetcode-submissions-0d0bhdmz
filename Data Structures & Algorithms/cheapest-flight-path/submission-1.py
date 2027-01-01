class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adjList = {i:[] for i in range(n)}
        
        for from_i, to_i, price_i in flights:
            adjList[from_i].append((price_i, to_i))

        # minHeap = [(0, 0, src)] # (stops, price, node) -> stops is priority here (more than min. price)
        # bcoz stops just increment by 1 after every step, there's no need of priority queue either as the
        ## front element will contain the lowest stop node anyway
        q = deque([(0, 0, src)])
        prices = [0 if airport==src else 1e9 for airport in range(n)]

        while q:
            stops, currPrice, node = q.popleft()

            if stops > k:
                continue

            for cost, toNode in adjList[node]:
                # update the min. price within max stops
                if currPrice + cost < prices[toNode] and stops <= k:
                    prices[toNode] = currPrice + cost
                    q.append((stops+1, currPrice + cost, toNode))

        return prices[dst] if prices[dst] != 1e9 else -1