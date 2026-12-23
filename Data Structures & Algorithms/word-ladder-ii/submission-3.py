class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        # Reverse parent graph: maps each word to all predecessors at (level - 1)
        # that lie on a shortest path from beginWord.
        adj = defaultdict(list)

        # Shortest BFS level at which each word in wordList was first reached.
        dist = {word: float("inf") for word in wordList}

        if endWord not in dist:
            return []

        q = deque([beginWord])
        level = 0

        while q:
            level += 1
            for _ in range(len(q)):
                front = q.popleft()

                # Generate all single-character neighbors of the current word.
                for j in range(len(front)):
                    orig = front[j]
                    for letter in "abcdefghijklmnopqrstuvwxyz":
                        if letter == orig:
                            continue

                        new_word = front[:j] + letter + front[j + 1 :]

                        # Accept neighbors that haven't been seen yet or were reached at the
                        # exact same shortest depth, so tied parents are all preserved.
                        if new_word in dist and dist[new_word] >= level:
                            adj[new_word].append(front)

                            # Already queued at this depth; skip re-enqueueing to avoid
                            # duplicate work while keeping the extra parent link above.
                            if dist[new_word] == level:
                                continue

                            dist[new_word] = level

                            # Stop expanding past endWord since longer ladders cannot be optimal.
                            if new_word != endWord:
                                q.append(new_word)

        ans: List[List[str]] = []

        # Walk backward from endWord to beginWord along recorded shortest-path parents.
        def dfs(node: str, curr: List[str]) -> None:
            if node == beginWord:
                ans.append(curr[::-1])
                return

            for nbr in adj[node]:
                curr.append(nbr)
                dfs(nbr, curr)
                curr.pop()

        # Skip backtracking if endWord was never reached during BFS.
        if dist[endWord] != float("inf"):
            dfs(endWord, [endWord])

        return ans
