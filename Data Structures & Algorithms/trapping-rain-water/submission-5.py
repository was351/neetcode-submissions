class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0 
        right = len(height)-1
        max_left = 0 
        max_right = 0 
        trapped = 0
        while left <= right:
            current = 0 
            if max_left <= max_right:
                current = max_left - height[left]
                if height[left] > max_left:
                    max_left = height[left]
                left += 1
            else:
                current = max_right - height[right]
                if height[right] > max_right:
                    max_right = height[right]
                right -= 1
            if current > 0:
                trapped += current
        
        return trapped
                

         


            

            
            
        




        