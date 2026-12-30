class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        has={0:1}
        count=0
        sum=0
        for i in range (0,len(nums)):
            sum=sum+nums[i]
            if sum-k in has:
                count=count+has[sum-k]
            has[sum]=has.get(sum,0)+1
        return count