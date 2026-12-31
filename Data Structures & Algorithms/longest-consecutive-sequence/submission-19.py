class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0 
        seen = set(nums)
        for num in seen:
            current = 1
            if num - 1 not in seen:
                while num + 1 in seen:
                    num = num + 1 
                    current += 1 
            if current > longest:
                longest = current 
        return longest 


                            


        

        