class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        for num in nums:
            index = abs(num) - 1
            nums[index] = -abs(nums[index])
        arr = []
        for i in range(len(nums)):
            if nums[i] > 0:
                arr.append(i + 1)
        return arr

        '''n = len(nums)
        arr = []
        for i in range(1, n+1):
            if i not in nums:
                arr.append(i)
        return arr''' #Time limit exceeds
        

        