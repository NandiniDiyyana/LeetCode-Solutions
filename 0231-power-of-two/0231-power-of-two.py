class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        '''if n <= 0:
            return False
        if n == 1:
            return True
        while n%2 == 0:
            if n == 2:
                return True
            n = n//2
        return False'''

        return n > 0 and (n & (n - 1)) == 0
        