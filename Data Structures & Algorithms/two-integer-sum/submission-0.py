class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        arr_list = {}
        for index,num in enumerate(nums):
            temp = target - num
            if temp in arr_list:
                # print(temp)
                # val = arr_list[temp]
                # print(val)
                return [arr_list[temp], index]
            arr_list[num] = index
            # print(arr_list)
        return []
        