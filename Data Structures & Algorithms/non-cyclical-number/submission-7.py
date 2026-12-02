class Solution:
    def isHappy(self, n: int) -> bool:
        slow, fast = n, self.sumOfSquares(n)

        while slow != fast:
            fast = self.sumOfSquares(fast)
            fast = self.sumOfSquares(fast)
            slow = self.sumOfSquares(slow)
        
        return True if fast == 1 else False


    def sumOfSquares(self,n: int) -> int:
        total = 0
        while n:
            digit = n%10
            total += (digit * digit)
            n = n // 10
        return total