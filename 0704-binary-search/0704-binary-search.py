class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        low=0
        high=len(nums)-1
        while low<=high:
            if nums[(high+low)//2]<target:
                low=(high+low)//2+1
            elif  nums[(high+low)//2]>target:
                high=(high+low)//2-1
            else:
                return (high+low)//2
        return -1