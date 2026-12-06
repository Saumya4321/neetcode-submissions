class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        x_dict = {y:v for v,y in enumerate(nums)}
        for i, x in enumerate(nums):
            complement = target - x
            if complement in x_dict and x_dict[complement]!=i:
                return [i,x_dict[complement]]

                


        