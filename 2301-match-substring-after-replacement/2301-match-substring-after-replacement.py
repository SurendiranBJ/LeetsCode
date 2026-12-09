class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        d={}
        for i,j in mappings:
            if j not in d:
                d[j]=set()
            d[j].add(i)
        lsub=len(sub)
        for i in range(0,len(s)-lsub+1):
            c=0
            for j in range(i,i+lsub):
                if s[j]==sub[c] or s[j] in d:
                    if s[j]==sub[c]:
                        c+=1
                    elif sub[c] in d[s[j]]:
                        c+=1
                    else:
                        break
                else:
                    break
            if c==lsub:
                return True
        return False