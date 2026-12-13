class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        adj = defaultdict(list)
        email_to_name = {}

        # 1. Build graph directly with email strings
        for acc in accounts:
            name = acc[0]
            first_email = acc[1]
            for email in acc[1:]:
                adj[first_email].append(email)
                adj[email].append(first_email)
                email_to_name[email] = name

        # 2. DFS over unvisited emails
        visited = set()
        res = []

        def dfs(email, group):
            visited.add(email)
            group.append(email)
            
            for nei in adj[email]:
                if nei not in visited:
                    dfs(nei, group)

        for email in email_to_name:
            if email not in visited:
                group = []
                dfs(email, group)
                res.append([email_to_name[email]] + sorted(group))

        return res