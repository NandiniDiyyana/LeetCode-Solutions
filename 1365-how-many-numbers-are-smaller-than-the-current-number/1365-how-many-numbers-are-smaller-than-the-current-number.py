class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        freq = [0] * 101
        for num in nums:
            freq[num] += 1
        for i in range(1, 101):
            freq[i] += freq[i - 1]
        return [freq[num - 1] if num > 0 else 0 for num in nums]


        '''ascending = sorted(nums)
        dic = {}
        for i in range(len(ascending)):
            if ascending[i] not in dic:
                dic[ascending[i]] = i
        arr = []
        for num in nums:
            arr.append(dic[num])
        return arr'''

        '''ans = []
        for i in range(len(nums)):
            count = 0
            for j in range(len(nums)):
                if nums[i] > nums[j]:
                    count += 1
            ans.append(count)
        return ans'''



