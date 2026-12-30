class Solution(object):
    def subarraysDivByK(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        hashmap = {0:1}
        prefixsum = 0
        total = 0
        for i in nums:
            prefixsum = (prefixsum + i) % k
            if prefixsum in hashmap:
                total+=hashmap[prefixsum]
                hashmap[prefixsum] += 1
            else:
                hashmap[prefixsum] = 1
        return total

        