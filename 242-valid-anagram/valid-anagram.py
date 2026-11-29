class Solution(object):
    def isAnagram(self, s, t):
        t=list(t)
        s=list(s)
        if len(s)!=len(t):
            return False
        s.sort()
        t.sort()
        if s==t:
            return True
        else:
            return False
        