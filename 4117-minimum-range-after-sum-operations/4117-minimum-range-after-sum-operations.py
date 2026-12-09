class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        li=[]
        li.append(a)
        li.append(c)
        li.append(b)
        ans=0
        n=0
        ans=max(li)-min(li)
        if ans==0:
            return 0
        while n!=101:
            li.sort()
            ans=min(ans,li[2]-li[0])
            li[2]=li[0]+li[1]
            n+=1
        return ans
