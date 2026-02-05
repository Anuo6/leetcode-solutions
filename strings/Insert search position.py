class Solution(object):
    def searchInsert(self, nums, target):
        if not nums:
            return 0
        for i, num in enumerate(nums):
            if num >= target:
                return i
        return len(nums)