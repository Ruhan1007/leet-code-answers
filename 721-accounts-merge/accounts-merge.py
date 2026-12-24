
class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        parent = {}

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            parent[find(x)] = find(y)

        email_to_name = {}

        # Initialize emails and connect emails in each account
        for account in accounts:
            name = account[0]

            for email in account[1:]:
                if email not in parent:
                    parent[email] = email

                email_to_name[email] = name
                union(account[1], email)

        # Group emails by their root parent
        groups = {}

        for email in parent:
            root = find(email)

            if root not in groups:
                groups[root] = []

            groups[root].append(email)

        # Build the final answer
        result = []

        for root, emails in groups.items():
            result.append([email_to_name[root]] + sorted(emails))

        return result
