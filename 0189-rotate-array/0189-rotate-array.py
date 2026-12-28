class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        k=k%len(nums)
        nums.reverse()
        arr1=nums[:k]
        arr2=nums[k:]
        nums[:]=arr1[::-1]+arr2[::-1]