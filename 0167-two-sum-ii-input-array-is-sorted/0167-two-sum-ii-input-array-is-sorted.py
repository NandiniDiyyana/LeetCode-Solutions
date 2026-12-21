class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        '''for i in range(len(numbers)):
            for j in range(i+1,len(numbers)):
                if numbers[i]+numbers[j] == target:
                    return [i+1,j+1]''' # brute force

        i = 0
        j = len(numbers) - 1
        while i < j:
            total = numbers[i] + numbers[j]
            if total == target:
                return i+1, j+1
            elif total > target:
                j -= 1
            else:
                i += 1