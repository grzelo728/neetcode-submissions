class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        diffs = defaultdict(int)
        
        for i in range(len(nums)):
            if target-nums[i] in diffs:
                return list([diffs[target-nums[i]], i])
            diffs[nums[i]]=i
        return[]