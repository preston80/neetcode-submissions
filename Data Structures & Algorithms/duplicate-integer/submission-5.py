class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        if len(nums) == 0:
            return False
        else:
            seen.add(nums[0])

        for index in range(1, len(nums)):
            if nums[index] in seen:
                return True
            else:
                seen.add(nums[index])

        return False