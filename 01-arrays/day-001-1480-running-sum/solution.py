class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        sums = []
        running_sum=0
        for i in nums:
            running_sum+=i
            sums.append(running_sum)
        return sums