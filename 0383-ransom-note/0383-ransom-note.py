class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        hash=[0]*26
        for i in magazine:
            k=ord(i)-ord("a")
            hash[k]=hash[k]+1
        for i in ransomNote:
            k=ord(i)-ord("a")
            hash[k]=hash[k]-1
        
        if min(hash) < 0:
            return False
        return True