class Solution(object):
    def sortedSquares(self, nums):
        n = len(nums)
        res = [0] * n
        left = 0
        right = n - 1

        for k in range(n-1,-1,-1):

            if abs(nums[left]) > abs(nums[right]):
                res[k] = nums[left]**2
                left += 1
            
            else:
                res[k] = nums[right] **2
                right -= 1
        
        return res