class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s)!=len(t):
            return False

        FreqS = {}
        FreqT = {}

        for n in s :
            FreqS[n] = FreqS.get(n,0)+1

        for n in t : 
            FreqT[n] = FreqT.get(n,0)+1

        return FreqS == FreqT    
        