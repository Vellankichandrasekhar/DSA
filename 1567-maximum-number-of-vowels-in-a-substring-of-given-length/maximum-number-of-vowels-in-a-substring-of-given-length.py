class Solution(object):
    def maxVowels(self, s, k):
        v={'a','e','i','o','u'}
        li=ri=0
        c=m=0
        while ri<len(s):
            if s[ri] in v:
                c+=1
            if ri-li+1==k:
                if c>m:
                    m=c
                if s[li] in v:
                    c-=1

                li+=1
            ri+=1
        return m   
        