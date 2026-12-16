class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        nums1=nums[:]
        nums1.sort()
        nums=list(set(nums))
        nums.sort()
        if nums==nums1:
            return False
        return True
        