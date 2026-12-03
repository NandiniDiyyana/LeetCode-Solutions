class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        '''ans = []
        for num in nums:
            if num != val:
                ans.append(num)
        nums[:] = ans'''

        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k
            




       
        