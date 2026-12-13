class Solution:
    def hammingWeight(self, n: int) -> int:

        binaryRep = bin(n)
        print(binaryRep)
        onesCount = 0

        while n > 0:
            n = n & (n-1)
            onesCount += 1 
            
        return onesCount
        