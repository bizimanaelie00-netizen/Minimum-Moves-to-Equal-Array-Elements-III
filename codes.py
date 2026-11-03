class Solution(object):
    def minMoves( nums):
        """
        
        :type nums: List[int]
        :rtype: int
        """
    
        count=0
        for i in range (len(nums)):
            while nums[i]<max(nums):
                nums[i]=nums[i]+1
                count=count+1

        if nums[i]==max(nums):
            nums[i]=max(nums)
        print (count)
       