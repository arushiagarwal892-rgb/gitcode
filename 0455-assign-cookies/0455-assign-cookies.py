class Solution(object):
    def findContentChildren(self, g, s):
        """
        :type g: List[int]
        :type s: List[int]
        :rtype: int
        """
        g.sort()
        s.sort()
        count=0
        j=0
        for i in g:
            while j<len(s):
                if i<=s[j]:
                    count=count+1
                    j=j+1
                    break
                else:
                    j=j+1
        return count