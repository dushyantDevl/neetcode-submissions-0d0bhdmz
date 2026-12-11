class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        E = len(edges)
        adjList = {i:[] for i in range(E+1)}

        # Using DFS traversal return true if the graph has cycle (at any moment)
        def hasCycle(currNode, prevNode, visited):
            if currNode in visited:
                return True

            visited.add(currNode)

            for neighbor in adjList[currNode]:
                if neighbor == prevNode:
                    continue
                
                if hasCycle(neighbor, currNode, visited):
                    return True
            return False

        for a,b in edges:
            adjList[a].append(b)
            adjList[b].append(a)

            # check for cycle in graph after connecting each node with a-b edge
            if hasCycle(a, -1, set()):
                return [a,b]

        return []