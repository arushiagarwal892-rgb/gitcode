class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        d1={}
        d2={}
        if len(s)!=len(t):
            return False
        for i in range (0,len(s)):
            if s[i] not in d1:
                d1[s[i]]=t[i]
            else:
                if d1[s[i]]!=t[i]:
                    return False
        for i in range (0,len(s)):
            if t[i] not in d2:
                d2[t[i]]=s[i]
            else:
                if d2[t[i]]!=s[i]:
                    return False
        return True