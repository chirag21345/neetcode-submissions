class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        sorted_array = nums
        for i in range(1, len(sorted_array)):
            if sorted_array[i] == sorted_array[i-1]:
                return True
        return False