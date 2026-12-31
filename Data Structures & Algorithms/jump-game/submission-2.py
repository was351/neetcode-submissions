class Solution:
    def canJump(self, nums: List[int]) -> bool:
        furthest = nums[0]
        cur = 0 
        while cur <= furthest:
            if cur + nums[cur] >= len(nums)-1:
                return True
            if cur + nums[cur] > furthest:
                furthest = cur + nums[cur]
            cur += 1
        return False 




    
        