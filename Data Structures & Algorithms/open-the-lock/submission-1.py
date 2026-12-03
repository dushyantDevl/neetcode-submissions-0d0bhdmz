class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        '''
        Questions with similar pattern:
        - Word Ladder (LC)
        - Find all jumping numbers less than x (GFG)
        - Gene Mutation (LC)
        - Sequential Digits (LC)
        - Open The Lock (current question)

        They ask similar subquestions:
        - Asks about number or word
        - Each digit or character can be changed
        - You've to reach a target word/number in minimum moves
        - List of words/numbers allowed/denied

        These are solved using BFS, since we need minimum to achieve target in minimum steps
        
        reason for this problem:
        - node: any state (any number pattern) of the lock
        - neighbors: only one change in any one of the slot
        - edges: undirected (wheel can turn anti CW or CW)

        neighbors of '0000' (1st level of BFS):
        - 1000, 9000, 0100, 0900, 0010, 0090, 0001, 0009
        level 2 of bfs will be neighbors of each of 8 neighbor above, so we've to traverse it like this 
        until we found the target while not traversing further after reaching any pattern from deadends
        '''
        visited = set(deadends)
        if "0000" in visited:
            return -1
        
        q = deque(["0000"])
        q.append("0000")

        minStep = 0 # it represent the increasing levels of BFS

        while q:
            noOfNeighbors = len(q) # to visit all neighbor at once (count as 1 level)

            for _ in range(noOfNeighbors):
                currState = q.popleft()

                if currState == target:
                    return minStep
                
                # appending next set of neighbors in queue (if not a deadend)
                for i in range(4):
                    currNumChar = currState[i]

                    # Roll back to 0 or 9 when wheel turns CW or Anti CW
                    inc = '0' if currNumChar == '9' else chr(ord(currNumChar)+1)
                    dec = '9' if currNumChar == '0' else chr(ord(currNumChar)-1)

                    for nextChar in (inc, dec):

                        ## make a new string (since its currState is immutable) by adding new 
                        ## neighbor character at ith index keeping the rest same as before (in currState)
                        nextState = currState[:i] + nextChar + currState[i + 1:]
                        
                        # We can also return immediately here, might not check all neighbors of next state
                        if nextState == target: 
                            return minStep + 1
                        
                        if nextState not in visited:
                            visited.add(nextState)
                            q.append(nextState)
            
            minStep += 1

        return -1
