class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        n = len(nums)
        mn = min(nums)

        seen = [False] * n
        for num in nums: 
            idx = num - mn
            if idx >= n or seen[idx]:
                return False 
            seen[idx] = True 
        return True 