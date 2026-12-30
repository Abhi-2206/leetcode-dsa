class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hash = {}

        for ch in arr:
            hash[ch] = hash.get(ch,0)+1
        
        for ch in arr:
            if hash[ch] == 1:
                k -=1
            
            if k == 0:
                return ch
        return ""