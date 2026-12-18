class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        '''ans = [0] * len(nums)
        for i in range(len(nums)):
            ans[i] = nums[i] * nums[i]
        return sorted(ans)'''

        ans = [0] * len(nums)
        left = 0
        right = len(nums) - 1
        index = len(nums) - 1
        while left <= right:
            if abs(nums[left]) < abs(nums[right]):
                ans[index] = nums[right] ** 2
                right -= 1
                index -= 1
            else:
                ans[index] = nums[left] ** 2
                left += 1
                index -= 1
        return ans


