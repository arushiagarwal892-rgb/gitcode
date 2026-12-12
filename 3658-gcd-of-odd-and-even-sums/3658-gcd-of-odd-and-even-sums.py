class Solution(object):
    def gcdOfOddEvenSums(self, n):
        """
        :type n: int
        :rtype: int
        """
        a=n*n
        b=n*(n+1)
        while a>0 and b>0:
            if a>b:
                a=a%b
            else:
                b=b%a
        if a==0:
            return b
        else:
            return a
