class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        ans=[]
        d={}
        for i in range (0,len(nums)):
            d[nums[i]]=d.get(nums[i],0)+1
        d=(sorted(d.items(),key=lambda x:x[1],reverse=True))
        return [x[0] for x in d[:k]]