class Solution(object):
    def secondHighest(self, s):
        a = []
        for i in range(len(s)):
            if s[i].isdigit():
                a.append(s[i])
        b = list(set(a))
        b.sort()
        if len(b) == 0 or len(b)==1:
            return -1
        else:
            return int(b[-2])