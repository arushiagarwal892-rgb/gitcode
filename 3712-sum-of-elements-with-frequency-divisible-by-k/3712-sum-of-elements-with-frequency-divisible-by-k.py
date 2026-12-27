class Solution(object):
    def sumDivisibleByK(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        ans=0
        hash=[0]*101
        for i in nums:
            hash[i]=hash[i]+1
        for i in range (0,len(hash)):
            if hash[i]%k==0 and hash[i]>0:
                ans=ans+(i)*hash[i]
        return ans