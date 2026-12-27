class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count=1
        j=1
        for i in range(0,len(nums)-1):
            while j<len(nums):
                if nums[j]!=nums[i]:
                    nums[i+1]=nums[j]
                    count=count+1
                    break
                j=j+1
            j=j+1
        return count