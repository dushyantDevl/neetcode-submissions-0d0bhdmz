class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordSet = set(wordList)
        
        if endWord not in wordSet:
            return 0
        
        ## Traverse the word from beginWord to endWord using BFS, a level here means checking all the
        ## words we can make (within wordList) by changing character from one position at a time, 
        ## to keep track of visited words, we'll just remove that word from wordSet
        q = deque([(beginWord, 1)]) # stores a word and its level

        while q:
            word, level = q.popleft()            
            
            for i in range(len(word)):
                ogWord = word[i]
                for j in range(ord('a'), ord('z')+1):
                    checkWithChar = chr(j)
                    if checkWithChar == ogWord:
                        continue
                    
                    # Create a NEW string using slicing (Immutable fix)
                    new_word = word[:i] + checkWithChar + word[i+1:]

                    if new_word in wordSet:
                        if new_word == endWord: # found the desired word, return the min. steps here
                            return level+1 # +1 bcoz that endWord will gonna be part of next level
                        wordSet.remove(new_word) # mark visited
                        q.append((new_word, level+1))

        return 0

