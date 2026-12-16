class Solution:
    def findDuplicate(self, paths: List[str]) -> List[List[str]]:
        from collections import defaultdict
        files = defaultdict(list)

        for path in paths:
            parts = path.split()
            directory = parts[0]

            for file in parts[1:]:
                name, content = file.split('(')
                files[content[:-1]].append(directory + '/' + name)

        return [group for group in files.values() if len(group) > 1]
