class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        hashmap = {}
        for i in nums:
            if i in hashmap:
                hashmap[i] += 1
            else:
                hashmap[i] = 1
        buckets = [[] for i in range(len(nums)+1)]
        for i in hashmap:
            buckets[hashmap[i]].append(i)
        result = []
        n=len(nums)
        while(len(result)<k) and n>=0:
            result+=buckets[n]
            n-=1
        return result
