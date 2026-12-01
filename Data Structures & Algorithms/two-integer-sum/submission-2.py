class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = []
        for i in range(len(nums)):
            need = target - nums[i]
            if need in seen:
                return [seen.index(need), i]
            else:
                seen.append(nums[i])
        return None

