class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        x=str(x)
        return self.pal(0,x)
    def pal(self,i,x):
        if i>= len(x)//2:
            return True
        if x[i]!=x[len(x)-i-1]:
            return False
        return self.pal(i+1,x)