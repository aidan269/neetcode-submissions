class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        nums = numbers
        t = target
        l, r = 0, len(nums) - 1 
        while l < r:
            if nums[l] + nums[r] > t:
                r -= 1 
            elif nums[r] + nums[l] < t:
                l += 1 
            else: 
                return [l + 1, r + 1]