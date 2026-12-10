class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dic={}
        for i in range(len(nums)):
            dic[nums[i]]=i
        for i, j in operations:
            if i in dic:
                nums[dic[i]]=j
                dic[j]=dic[i]
        return nums