class Solution(object):
    def moveZeroes(self, l):
        # ni=0
        # for zi in range(0,len(nums)):
        #     if nums[zi]!=0:
        #         nums[ni],nums[zi]=nums[zi],nums[ni]
        #         ni+=1

        li=r=0
        for i in range(0,len(l)):
            if l[r]!=0:
                l[r],l[li]=l[li],l[r]
                li+=1
            r+=1

    
        
                
        
        