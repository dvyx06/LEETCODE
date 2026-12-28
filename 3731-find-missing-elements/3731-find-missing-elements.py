class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        n =len(nums)
        k=list(range(min(nums), max(nums) + 1))
        d=list(set(k)-set(nums))
        f=sorted(d)
        return f