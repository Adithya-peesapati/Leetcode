class Solution(object):
    def GCD(self,a,b):
        while b!= 0:
            a,b = b, a % b
        return a
    def subarrayGCD(self, nums, k):
        count = 0
        for i in range(len(nums)):
            gcd = 0
            for j in range(i,len(nums)):
                gcd = self.GCD(gcd,nums[j])
                if gcd == k:
                    count += 1
        
        return count