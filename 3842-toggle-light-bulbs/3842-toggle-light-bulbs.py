class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        arr = [0] * 100
        for i in range(len(bulbs)):
            if arr[bulbs[i] - 1] == 0:
                arr[bulbs[i] - 1] += 1
            else:
                arr[bulbs[i] - 1] -= 1
        ans = []
        for i in range(len(arr)):
            if arr[i] == 1:
                ans.append(i + 1)
        return ans
        