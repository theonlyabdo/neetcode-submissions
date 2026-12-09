class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        c = Counter(nums)
        n = len(nums)

        a = []
        for item,freq in c.items():
            if freq > math.floor(n / 3):
                a.append(item)
        
        return a