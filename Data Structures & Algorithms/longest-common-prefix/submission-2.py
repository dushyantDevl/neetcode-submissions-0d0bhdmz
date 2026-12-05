class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ## since we've to find the longest *common* prefix we can just start with the first string
        ## in `strs`, compare its characters with each remaining string, if didn't match, shrink it
        ## the resultant remaining string will be the longest common prefix
        
        n = len(strs)
        res = strs[0]
         
        for i in range(1, n):
            j = 0

            while j < min(len(res), len(strs[i])):
                if res[j] != strs[i][j]:
                    break
                
                j += 1 # increase until we're finding common character

            # now `j` points at just after the last common character found among strings in `strs`
            res = res[:j] # `j` is exclusive so this will shrink `res` and only left with common prefix

        return res