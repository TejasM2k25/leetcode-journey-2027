class Solution(object):
    def findMaxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hashmap = {0:-1}
        maxlen = 0
        prefixsum = 0
        for i in range(len(nums)):
            if nums[i]==1:
                prefixsum+=1
            else:
                prefixsum-=1
            if prefixsum in hashmap:
                maxlen = max(maxlen,i-hashmap[prefixsum])
            else:
                hashmap[prefixsum]=i
        return maxlen


        