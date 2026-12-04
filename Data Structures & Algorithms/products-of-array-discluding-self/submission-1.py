class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros = nums.count(0)
        if zeros > 1:
            return [0] * len(nums)
        elif zeros == 1:
            total = 1
            idx = 0
            for i in range(len(nums)):
                if nums[i] == 0:
                    idx = i
                else:
                    total = total * nums[i]
            res = [0] * len(nums)
            res[idx] = total
            return res
        else:
            total = 1
            for i in nums:
                total = total * i
            res = []
            for i in nums:
                element = int(total / i)
                res.append(element)
            return res

            
        
        
        
        
        