class Solution(object):
    def findPoisonedDuration(self, timeSeries, duration):
        """
        :type timeSeries: List[int]
        :type duration: int
        :rtype: int
        """
        ans=0
        for i in range (0,len(timeSeries)-1):
            ans=ans+min((timeSeries[i+1]-timeSeries[i]),duration)
        if timeSeries:
            ans=ans+duration
        return ans