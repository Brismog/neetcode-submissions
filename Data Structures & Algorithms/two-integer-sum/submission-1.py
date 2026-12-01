class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashset = {}

        for index, value in enumerate(nums):
            diff = target - value
            if diff in hashset:
                return [hashset[diff], index]
            hashset[value] = index
        return