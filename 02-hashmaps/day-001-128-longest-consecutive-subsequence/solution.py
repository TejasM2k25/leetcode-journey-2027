class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0
        max_length = 1
        nums_set = set(nums)
        for i in nums_set:
            sequence_length=1
            if i-1 in nums_set:
                continue
            else:
                while i+1 in nums_set:
                    sequence_length+=1
                    i+=1
            max_length = max(max_length,sequence_length)
        return max_length

        