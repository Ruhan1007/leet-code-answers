class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        m, n = len(mat), len(mat[0])
        if m * n != r * c:
            return mat

        nums = [x for row in mat for x in row]
        return [nums[i * c:(i + 1) * c] for i in range(r)]