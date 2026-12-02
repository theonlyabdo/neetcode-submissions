class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        happy = n

        while happy != 1:
            if happy in seen:
                return False

            seen.add(happy)

            total = 0
            while happy:
                total += (happy % 10) ** 2
                happy //= 10

            happy = total

        return True