class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        n=len(pattern)
        hash=[0]*26
        words=s.split()
        if len(words)!=n:
            return False
        words=words[:n]
        if len(set(words))!=len(set(pattern)):
            return False
        for i in range(0,n):
            k=ord(pattern[i])-ord("a")
            if hash[k]==0:
                hash[k]=words[i]
            else:
                if hash[k]!=words[i]:
                    return False
        return True