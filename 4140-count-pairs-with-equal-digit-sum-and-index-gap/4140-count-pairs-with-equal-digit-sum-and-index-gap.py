class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        di={}
        for i in range(len(nums)):
            total = 0
            n=nums[i]
            while  n> 0:
                total += n % 10
                n //= 10
            if total in di:
                di[total].append(i)
            else:
                di[total]=[]
                di[total].append(i)
        ans=0
        for s,idx in di.items():
            if len(idx)>1:
                idx.sort()
                i=0
                j=1
                while i<=j and j<len(idx) and i<len(idx):
                    if i==j:
                        j+=1
                        continue
                    if idx[j]-idx[i]>=d:
                        ans+=(len(idx)-j)
                        i+=1
                    else:
                        j+=1
                    
        return ans