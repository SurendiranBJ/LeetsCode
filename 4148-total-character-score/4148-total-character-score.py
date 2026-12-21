class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        ans=0
        for i in range(len(chars)):
            if chars[i] in word:
                c=word.count(chars[i])
                if c>=limits[i]:
                    ans+=limits[i]
                else:
                    ans+=c
        return ans