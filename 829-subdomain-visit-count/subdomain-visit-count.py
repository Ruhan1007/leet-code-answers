class Solution:
    def subdomainVisits(self, cpdomains: list[str]) -> list[str]:
        counts = {}
        for cp in cpdomains:
            rep, domain = cp.split()
            rep = int(rep)
            parts = domain.split('.')
            for i in range(len(parts)):
                sub = '.'.join(parts[i:])
                counts[sub] = counts.get(sub, 0) + rep
        return [f"{count} {domain}" for domain, count in counts.items()]