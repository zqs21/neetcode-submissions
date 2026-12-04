class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n

        prefix = 1
        #makes the index the product of all the left elements
        for i in range(n):
            res[i] = prefix 
            prefix *= nums[i]

        #multiply w all the elements from the right
        postfix = 1
        for i in range(n - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        
        return res