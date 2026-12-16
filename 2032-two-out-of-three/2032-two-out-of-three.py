class Solution(object):
    def twoOutOfThree(self, nums1, nums2, nums3):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :type nums3: List[int]
        :rtype: List[int]
        """
        ans=[]
        nums1=set(nums1)
        nums2=set(nums2)
        nums3=set(nums3)
        nums4=list(nums1)+list(nums2)+list(nums3)
        hash={}
        for i in nums4:
            hash[i]=hash.get(i,0)+1
        for i in hash:
            if hash[i]>=2:
                ans.append(i)
        return ans

