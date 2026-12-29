class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k=0
        while k < len(nums):
            if(val==nums[k]):
                nums.remove(val)
            else:
                k=k+1

        return len(nums)
              