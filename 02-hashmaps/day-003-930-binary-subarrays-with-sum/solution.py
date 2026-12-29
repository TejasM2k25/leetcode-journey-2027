class Solution(object):
    def numSubarraysWithSum(self, nums, goal):
        """
        :type nums: List[int]
        :type goal: int
        :rtype: int
        """
        prefixsum=0
        hashmap = {0:1}
        total = 0
        for i in nums:
            prefixsum+=i
            desired = prefixsum - goal
            if desired in hashmap:
                total += hashmap[desired]
            if prefixsum in hashmap:
                hashmap[prefixsum]+=1
            else:
                hashmap[prefixsum]=1
        return total
            

            