from collections import Counter
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        di=Counter(nums)
        c=0
        ans=[]
        while c!=len(nums):
            cd=dict(sorted(di.items(), key=lambda item: item[1], reverse=True))
            sol=[]
            for i,j in cd.items():
                if j!=0:
                    sol.append(i)
                    di[i]-=1
                    c+=1
            sol.sort()
            ans.extend(sol)
        return ans