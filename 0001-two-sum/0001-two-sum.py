class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        '''for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    return i,j'''

        dic = {}
        for i in range(len(nums)):
            num = target - nums[i]
            if num not in dic:
                dic[nums[i]] = i
            else:
                return [dic[num],i] 

        