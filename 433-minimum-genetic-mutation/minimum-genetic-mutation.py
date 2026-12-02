class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        from collections import deque

        bank = set(bank)
        queue = deque([(startGene, 0)])
        visited = {startGene}
        genes = "ACGT"

        while queue:
            gene, steps = queue.popleft()

            if gene == endGene:
                return steps

            for i in range(8):
                for char in genes:
                    new_gene = gene[:i] + char + gene[i + 1:]

                    if new_gene in bank and new_gene not in visited:
                        visited.add(new_gene)
                        queue.append((new_gene, steps + 1))

        return -1