class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        children, cookies = len(g), len(s)
        
        ## sorting both will help in picking the cookie with min. size first, so that greedily
        ## it'll maximize the number of cookies that can be given to children
        g.sort()
        s.sort()
        
        i = j = 0

        while i < children and j < cookies:
            if g[i] <= s[j]: # child will get cookie only if it satisfies its greed
                i += 1 # move onto next child

            ## move onto next cookie in both cases, when the current one is given to child or when 
            ## it couldn't satisfies the child's greed (that's why move onto bigger one)
            j += 1
        
        ## this will now point to the child (or total children size) which couldn't got cookie
        ## bcoz its the 0 based indexing list
        return i