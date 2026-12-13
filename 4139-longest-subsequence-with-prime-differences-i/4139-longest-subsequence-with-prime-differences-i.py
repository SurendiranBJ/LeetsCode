class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        if len(nums)==1:
            return 1
        ans=0
        if len(nums)%2==0:
            return len(nums)//2
        else:
            return int(len(nums)/2+0.5)