class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        hash=[0]*101
        for i in range (0,len(bulbs)):
            if hash[bulbs[i]]==0:
                hash[bulbs[i]]=1
            else:
                hash[bulbs[i]]=0
        return [i for i, val in enumerate (hash) if val==1]
