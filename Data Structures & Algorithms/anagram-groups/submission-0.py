class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for x in strs:
            count = [0]*26
            for c in x:
                count[ord(c)-ord('a')]+=1
            key = tuple(count)
            groups.setdefault(key,[]).append(x)
        
        return list(groups.values())
        


    
        
        
        