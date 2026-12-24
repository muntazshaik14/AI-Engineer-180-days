#running sum of 1d array
class Solution(object):
    def runningSum(self, nums):
        s=0
        result=[]
        for n in nums:
            s=s+n
            result.append(s)
        return result