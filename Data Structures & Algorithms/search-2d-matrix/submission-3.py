class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        num_rows = len(matrix)
        num_cols = len(matrix[0])
        right = (num_rows-1) * num_cols + (num_cols-1)
        while left <= right:
            middle = (left + right) // 2 
            middle_row = middle // num_cols
            middle_col = middle % num_cols 
            if matrix[middle_row][middle_col] == target:
                return True
            elif matrix[middle_row][middle_col] > target:
                right = middle - 1 
            else:
                left = middle + 1 
        return False 
      

