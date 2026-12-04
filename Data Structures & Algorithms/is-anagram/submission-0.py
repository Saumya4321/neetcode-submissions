class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        word1 = dict()
        word2 = dict()
        for x in s:
            if x in word1:
                word1[x] = word1[x]+1
            else:
                word1[x]=1

        for y in t:
            if y in word2:
                word2[y] = word2[y]+1
            else:
                word2[y]=1
            
        return word1 == word2

        