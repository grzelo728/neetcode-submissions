class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums)==2:
            if nums[0]+nums[1]==target:
                return list([0,1])
        else:
            for i in range(len(nums)):
                for j in range(i+1, len(nums)):
                    if nums[i]+nums[j]==target:
                        return list([i, j])
        return []