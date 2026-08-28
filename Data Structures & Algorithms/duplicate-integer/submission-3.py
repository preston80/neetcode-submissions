class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        i = 0

        if (len(nums) == 0):
            return False
        else:
            seen.add(nums[0])

        for num in range(1, len(nums)):
            if nums[num] in seen:
                return True
            else:
                seen.add(nums[num])
        
        return False
            

            