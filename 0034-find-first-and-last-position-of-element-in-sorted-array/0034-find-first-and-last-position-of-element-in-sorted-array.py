class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def find(first):
            low, high = 0, len(nums) - 1
            result = -1

            while low <= high:
                mid = (low + high) // 2

                if nums[mid] < target:
                    low = mid + 1
                elif nums[mid] > target:
                    high = mid - 1
                else:
                    result = mid
                    if first:
                        high = mid - 1  
                    else:
                        low = mid + 1    

            return result

        return [find(True), find(False)]