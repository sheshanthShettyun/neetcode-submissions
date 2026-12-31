class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):

            return False

        FreqS ={}
        FreqT ={}

        for i in s:
            FreqS[i] = FreqS.get(i,0)+1

        for i in t:
            FreqT[i] = FreqT.get(i,0)+1

        return FreqS==FreqT

           



        
