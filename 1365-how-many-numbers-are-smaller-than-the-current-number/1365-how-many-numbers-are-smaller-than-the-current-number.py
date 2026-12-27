class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
       n=[]
       for i in range(len(nums)):
        count=0

        for j in range(len(nums)):
            if nums[j]<nums[i]:
                count+=1
        n.append(count)
       return n
         