class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        total=0
        prefixsum=0
        hashmap={0:1}
        for num in nums:
            prefixsum += num
            desired = prefixsum - k
            if desired in hashmap:
                total += hashmap[desired]
            hashmap[prefixsum] = hashmap.get(prefixsum,0) + 1
        return total
            

        


        