class Solution(object):
    def distributeCandies(self, candyType):
        """
        :type candyType: List[int]
        :rtype: int
        """
        n=(len(candyType)/2)
        candyType=set(candyType)
        l=len(candyType)
        return min(l,n)