class Solution:
    def splitIntoFibonacci(self, num: str) -> list[int]:
        n = len(num)
        result = []
        
        def backtrack(index):
            if index == n:
                return len(result) >= 3
            
            for end in range(index, n):
                if end > index and num[index] == '0':
                    break
                
                val = int(num[index:end + 1])
                if val > 2**31 - 1:
                    break
                
                if len(result) >= 2:
                    if val > result[-1] + result[-2]:
                        break
                    if val < result[-1] + result[-2]:
                        continue
                
                result.append(val)
                if backtrack(end + 1):
                    return True
                result.pop()
            
            return False
        
        backtrack(0)
        return result