class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        j=1
        count=1
        count1=1
        for i in range (0,len(nums)-1):
            while j<len(nums):
                if nums[i]==nums[j] and count1<2:
                    count=count+1
                    count1=count1+1
                    nums[i+1]=nums[j]
                    j=j+1
                    break
                elif nums[i]!=nums[j]:
                    count1=1
                    nums[i+1]=nums[j]
                    count=count+1
                    j=j+1
                    break
                else:
                    j=j+1
        return count