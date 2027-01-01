class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        gap = float("inf")
        closest_to_target = float("inf")
        for i in range(len(nums)-2):
            left = i+1
            right = len(nums)-1
            while left < right:
                current_gap = nums[left] + nums[right] + nums[i] - target
                if abs(current_gap) < gap:
                    gap = abs(current_gap)
                    closest_to_target = target + current_gap
                if current_gap == 0:
                    return target
                elif current_gap < 0:
                    left+=1
                else:
                    right-=1
        return closest_to_target
