class Solution(object):
    def digitSum(self, s, k):
        while len(s)>k:
            sum=[]
            for i in range(0,len(s),k):
                ss=s[i:i+k]
                ds=0
                for d in ss:
                    ds+=int(d)
                sum.append(str(ds))
            s="".join(sum)
        return s   