class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        ## Make adjacency list in such a way that if `a/b = 4` can be written as  edge from node `a` to `b`
        ## with weight `4` i.e. `a--4-->b` similarly for `b/a` it'll be `1/4` so make edge from `b` to `a`
        ## with weight `1/4` i.e. `a--1/4-->b`.
        ## to traverse this graph we'll start with product=1, then for queries like `a/c` we'll traverse 
        ## from node a to node c (if there's a path) while multiplying their weights
        ## For e.g. if adjacency list contains:
        #### a -> (b,4)
        #### b -> (a,1/4)
        #### b -> (c,1)
        #### c -> (a,1)
        ## we can find a/c by going from a to b to c which is just a/b * b/c = a/c = 4 * 1 = 4
        ## in case when queries cant be found just store -1 for that query
        
        adjList = defaultdict(list)
        
        for i, (num,den) in enumerate(equations):
            adjList[num].append((den, values[i]))
            adjList[den].append((num, 1 / values[i]))

        def dfs(src, dst, vis):
            if src == dst:
                return 1

            vis.add(src)

            for neighbor, weight in adjList[src]:
                if neighbor not in vis:
                    res = dfs(neighbor, dst, vis)
                    if res != -1:
                        return weight * res

            return -1 # couldn't reached to destination node

        res = []

        for num,den in queries:
            if num not in adjList or den not in adjList:
                res.append(-1)
            else:
                res.append(dfs(num, den, set()))

        return res
