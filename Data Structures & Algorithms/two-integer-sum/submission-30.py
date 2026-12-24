from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        diffs = defaultdict(list)
        for i in range(len(nums)):
            diffs[nums[i]].append(i)
        
        for num in nums:
            if target-num in diffs:
                if target-num==num and len(diffs[num])==2:
                    return diffs[num]
                elif target-num==num and len(diffs[num])==1:
                    pass
                else:
                    return list([diffs[num][0], diffs[target-num][0]])
        return []
