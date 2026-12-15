class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: int
        """
        count=0
        flag=False
        hash=[0]*90
        for i in s:
            n=ord(i)-ord('a')
            hash[n]=hash[n]+1
        for i in range(0,len(hash)):
            if hash[i]>=2:
                count=count+(hash[i]//2)*2
                hash[i]=hash[i]-(hash[i]//2)*2
            if hash[i]==1:
                flag=True
        if flag==True:
            count=count+1
        return count