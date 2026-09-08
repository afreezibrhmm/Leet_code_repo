class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0
        ins_ind = 1
        for i in range(1,len(nums)):
            if nums[i]!=nums[i-1]:
                nums[ins_ind]=nums[i]
                ins_ind += 1
        return ins_ind
                
        return nums

        