class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        fwd_prod = [1] * n
        bwd_prod = [1] * n
        j = n - 2
        for i in range(1, len(nums)):
            fwd_prod[i] = fwd_prod[i-1] * nums[i-1]
            bwd_prod[j] = bwd_prod[j+1] * nums[j+1]
            j = j - 1
        
        return [a * b for a, b in (zip(bwd_prod, fwd_prod))]