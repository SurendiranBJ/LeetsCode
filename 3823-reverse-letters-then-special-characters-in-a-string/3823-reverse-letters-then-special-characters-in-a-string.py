class Solution:
    def reverseByType(self, s: str) -> str:
        st=""
        sp=""
        li=[0 for i in range(len(s))]
        for i in range(len(s)):
            if s[i].isalpha():
                li[i]=1
                st+=s[i]
            else:
                sp+=s[i]
        st=st[::-1]
        sp=sp[::-1]
        ans=''
        spn=0
        stn=0
        for i in li:
            if i==0:
                ans+=sp[spn]
                spn+=1
            else:
                ans+=st[stn]
                stn+=1
        return ans
