class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        # if n<10:
        #     return False
        i=10
        while n>0:
            n=n-i
            if n<0 and i%2==0:
                return False
            elif n<0 and i%2!=0:
                return True
            elif n==0 and i%2==0:
                return True
            elif n==0 and i%2!=0:
                return False  
            i=i-1