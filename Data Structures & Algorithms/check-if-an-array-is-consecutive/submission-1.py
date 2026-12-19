class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        n = len(nums)
        x = min(nums)

        return set (nums) == set(range(x, x + n))