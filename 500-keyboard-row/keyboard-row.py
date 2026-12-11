class Solution(object):
    def findWords(self, words):
        r1='qwertyuiop'
        r2='asdfghjkl'
        r3='zxcvbnm'
        res=[]
        for i in words:
            w=i.lower()
            if all(c in r1 for c in w):
                res.append(i)
            elif all(c in r2 for c in w):
                res.append(i)
            elif all(c in r3 for c in w):
                res.append(i)

        return res
        