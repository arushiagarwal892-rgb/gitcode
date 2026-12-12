class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        p=1
        nums = [abs(x) for x in nums]
        nums.sort()
        return nums[-1]*nums[-2]*100000
