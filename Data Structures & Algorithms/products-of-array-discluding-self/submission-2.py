class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        x = []
        y = [1]*len(nums)

        for i in range(len(nums)):
            if i != len(nums):

                x = nums[0:i]+nums[i+1:]
            else:
                x = nums[0:i]
            for j in x:
                #y[i] = 1
                y[i] *=j
        x = []
        return y

            

        