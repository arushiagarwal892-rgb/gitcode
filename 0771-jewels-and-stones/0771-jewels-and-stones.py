class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        ans=0
        jewels=list(set(jewels))
        for i in jewels:
            if i in stones:
                ans=ans+stones.count(i)
        return  ans