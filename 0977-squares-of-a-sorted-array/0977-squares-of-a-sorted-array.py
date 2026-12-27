class Solution(object):
    def sortedSquares(self, nums):
        result=[i*i for i in nums]
        result.sort()
        return result