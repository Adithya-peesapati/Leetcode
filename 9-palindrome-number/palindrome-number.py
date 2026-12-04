class Solution(object):
    def isPalindrome(self, x):
        r = 0
        res = 0
        temp = x
        while(x>0):
            r = x%10
            res = res*10 + r
            x = x//10
        if(temp==res):
            return True
        else:
            return False
        