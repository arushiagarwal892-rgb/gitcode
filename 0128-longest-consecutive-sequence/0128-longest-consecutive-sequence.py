class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums)==0:
            return 0
        nums=set(nums)
        count1=1
        ans=1
        for i in nums:
            if i-1 not in nums:
                count1=1
                current=i
                while current+1 in nums:
                    count1=count1+1
                    current=current+1
                ans=max(ans,count1)
        ans=max(ans,count1)
        return ans