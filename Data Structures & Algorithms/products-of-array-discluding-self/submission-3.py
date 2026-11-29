class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        x = [1] * len(nums)
        y = [1] * len(nums)
        z = [1] * len(nums)
        for i in range(len(nums)-2, -1, -1):
            x[i] = nums[i+1] * x[i+1]
        for i in range(1, len(nums)):
            y[i] = nums[i-1] * y[i-1]
        for i in range(len(nums)):
            z[i] = x[i] * y[i]

        return z


