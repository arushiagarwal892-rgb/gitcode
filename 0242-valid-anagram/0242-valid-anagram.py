class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s)!=len(t):
            return False
        n=len(s)
        hash1=[0]*26
        hash2=[0]*26
        for i in s:
            k=ord(i)-ord('a')
            hash1[k]=hash1[k]+1
        for i in t:
            k=ord(i)-ord('a')
            hash2[k]=hash2[k]+1
        if hash1==hash2:
            return True
        return False