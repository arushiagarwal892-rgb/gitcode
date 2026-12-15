class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        hash=[0]*26
        for i in s:
            k=ord(i)-ord("a")
            hash[k]=hash[k]+1
        for i in range(0,len(s)):
             k=ord(s[i])-ord("a")
             if hash[k]==1:
                return i
        return -1