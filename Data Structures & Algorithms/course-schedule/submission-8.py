class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # We can think of this problem as a directed graph and find if a valid Topological Sort exist
        # i.e the order of node in a such a way that the node which has some outgoing edge to a certain
        # node appears first in order and a graph is DAG (Directed Acyclic Graph), for this problem we 
        # can assume that that the directed edge is from prerequisite to course (which can only be
        # done after prerequisite) and the cycle here means we've stuck in a loop where we can't do
        # a course before some prerequisite but that prerequisite itself depends on that course
        # therefore cycle means all courses cant be done
        
        adjList = {i:[] for i in range(numCourses)}

        # convert the `prerequisites` into a graph map
        for course, prerequisite in prerequisites:
            # assuming a directed edge from prerequisite to course
            adjList[prerequisite].append(course)

        visited, pathVisited = [False] * numCourses, [False] * numCourses

        def hasCycle(node): # detects cycle in a directed graph using DFS
            visited[node] = pathVisited[node] = True

            for neighbor in adjList[node]:
                if not visited[neighbor]:
                    if hasCycle(neighbor):
                        return True
                
                # If the node is previously visited but again comes in path => cycle
                elif pathVisited[neighbor]:
                    return True

            ## unmark after every path traversal i.e. after dfs through one node ends, so that 
            ## same node can be visited again via different path (if path is available for it)
            pathVisited[node] = False

            return False


        for course in range(numCourses):
            if not visited[course]:
                if hasCycle(course):
                    return False

        return True