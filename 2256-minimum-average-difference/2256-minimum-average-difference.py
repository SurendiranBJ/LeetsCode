class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        prefix=[]
        prefix.append(nums[0])
        for i in range(1,len(nums)):
            prefix.append(prefix[i-1]+nums[i])
        s=sum(nums)
        mini=float("inf")
        idx=0
        for i in range(len(nums)):
            if i!=len(nums)-1:
                sol=abs( (prefix[i]//(i+1))-((s-prefix[i])//(len(nums)-(i+1)) ) )
                print(sol)
            else:
                sol=abs((prefix[i]//(i+1)))
                print(sol)
            if sol<mini:
                idx=i
                mini=sol
        return idx
