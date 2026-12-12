class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts)
        dsu = DSU(n)

        # since mails are unique, using them as a key, store their value as the name of the person
        # which here is represented by its index or a node in DSU
        mailToNodeMap = {}

        for node in range(n):
            # traverse all the mails of person at i
            for j in range(1, len(accounts[node])):
                mail = accounts[node][j]

                ## when mail appears first time in this search just assign that with the name (or node)
                ## with which it was associated to in the `accounts` list
                if mail not in mailToNodeMap:
                    mailToNodeMap[mail] = node
                else:
                    dsu.unionBySize(node, mailToNodeMap[mail])

        ## DSU is now created but now we've to find the main root parent node of each mail using 
        ## `findRootNode` so that we can store all the mails in one list belonging to the person
        ## unlike before whereas mails of single person probably were in different list

        mergedMail = [[] for _ in range(n)]
        for mail, node in mailToNodeMap.items():
            # find the person who does this mail belongs to
            node = dsu.findRootNode(node)
            mergedMail[node].append(mail)

        ## Now put all the users and mail in a single list with inside containing user as the first element
        ## i.e. at 0 index followed by their mails in sorted order
        res = []
        
        for i in range(n):
            if len(mergedMail[i]) == 0:
                ## its possible that after merging all the mails, lists in the `accounts` which has 
                ## overlapping mails before got vanish, bcoz after merging we've find out the multiple
                ## list of mails belong to the same person
                continue
            
            mergedMail[i].sort()

            temp = [accounts[i][0]] # inside list will contain person name at first
            for mail in mergedMail[i]:
                temp.append(mail)
            res.append(temp)
            
        return res

class DSU:
    def __init__(self, noOfNodes: int) -> None:
        self.parent = [i for i in range(noOfNodes)]
        self.size = [1] * noOfNodes

    def findRootNode(self, node: int) -> int:
        if node != self.parent[node]:
            self.parent[node] = self.findRootNode(self.parent[node])
        return self.parent[node]

    def unionBySize(self, nodeU: int, nodeV: int) -> None:
        uParent, vParent = self.findRootNode(nodeU), self.findRootNode(nodeV)

        if uParent == vParent:
            return

        if self.size[uParent] > self.size[vParent]:
            self.parent[vParent] = uParent
            self.size[uParent] += self.size[vParent]
        else:
            self.parent[uParent] = vParent
            self.size[vParent] += self.size[uParent]


