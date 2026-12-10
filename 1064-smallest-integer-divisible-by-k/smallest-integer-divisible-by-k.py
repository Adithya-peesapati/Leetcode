class Solution(object):
    def smallestRepunitDivByK(self, k):
        n = 1
        if k % 2== 0 or k % 5 == 0:
            return -1
        while True:
            if(n%k==0):
                return len(str(n))
            n = n*10 + 1
        return -1
            