class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0]*len(nums)
        prefix_arr = [0] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                prefix_arr[i] = nums[0]
            else:
                prefix_arr[i] = prefix_arr[i-1] * nums[i]
        
        postfix_arr = [0]*len(nums)
        for i in range(len(nums)-1,-1,-1):
            if i == len(nums)-1:
                postfix_arr[i] = nums[-1]
            else:
                postfix_arr[i] = postfix_arr[i+1] * nums[i]
        
        for i in range(len(nums)):
            if i == 0:
                res[i] = postfix_arr[1]
            elif i == len(nums) - 1:
                res[i] = prefix_arr[len(nums)-2] 
            else:
                res[i] = prefix_arr[i-1] * postfix_arr[i+1]
        
        return res
        