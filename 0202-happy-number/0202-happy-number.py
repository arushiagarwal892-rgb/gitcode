class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        h=set()
        a=0
        while True:
            if n==1:
                return True
            n=str(n)
            if n in h:
                return False
            h.add(n)
            for i in n:
                a=a+int(i)*int(i)
            n=a
            a=0
        return True