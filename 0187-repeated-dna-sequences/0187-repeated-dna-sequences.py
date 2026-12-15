class Solution(object):
    def findRepeatedDnaSequences(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        ans=[]
        hash={}
        if len(s)<10:
            return []
        start=0
        end=10
        while end<=len(s):
            key=s[start:end]
            hash[key]=hash.get(key,0)+1
            start=start+1
            end=end+1
        for i in hash.keys():
            if hash[i]>1:
                ans.append(i)
        return ans