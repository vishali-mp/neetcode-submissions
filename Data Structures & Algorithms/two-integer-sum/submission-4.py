class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_map = {}

        for idx, num in enumerate(nums):
            num_map[num] = idx

        for idx, num in enumerate(nums):
            val = target - num
            if val in num_map and num_map[val] != idx:
                return [idx, num_map[val]]
            
        