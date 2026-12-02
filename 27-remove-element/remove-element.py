class Solution(object):
    def removeElement(self, l, val):
        li=0
        for ri in range(len(l)):
            if l[ri]!=val:
                l[li]=l[ri]
                li+=1
        return li
        
        

        