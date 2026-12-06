class Solution:
    def constructTransformedArray(self, nums: List[int]) -> List[int]:
        result = []
        length = len(nums)
        for i in range(length):
            index = (nums[i] + i) % length
            result.append(nums[index])
        return result

