class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        wordSet = set(wordList)  # for faster search & deletion
        if endWord not in wordSet:
            return []

        q = deque([[beginWord]])
        res: List[List[str]] = []

        while q:
            validWordsVisitedAtThisLevel = set()
            
            ## bcoz python's for loop doesn't check for loop condition before every iteration but stops
            ## only when the iterator receive StopIteration, we can directly use `len(q)` here 
            ## i.e. we don't have to store the length before even tho the length of queue is changing 
            ## inside the loop
            for _ in range(len(q)):
                currQWordList = q.popleft()

                ## next word will be created by changing one character from the last word 
                ## in the list inside queue
                lastWord = currQWordList[-1]

                # generate all new words from lastWord by just changing a single character from it
                for i in range(len(lastWord)):
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        if ch == lastWord[i]:
                            continue
                        
                        # keeping the lastWord same, only updating the characters at position `i`
                        newWord = lastWord[:i] + ch + lastWord[i + 1 :]

                        if newWord in wordSet:  # only valid if its present in wordList
                            validWordsVisitedAtThisLevel.add(newWord)
                            
                            newWordList = currQWordList + [newWord]
                            
                            if newWord == endWord:
                                res.append(newWordList)
                            else:
                                q.append(newWordList)

            ## remove the neighbor words that are visited at this level from wordSet (only after checking
            ## for all the lists on a particular level inside queue)
            wordSet -= validWordsVisitedAtThisLevel

            if res:
                break

        return res