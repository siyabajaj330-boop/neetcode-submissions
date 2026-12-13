class Solution:
    def hammingWeight(self, n: int) -> int:

        binaryRep = bin(n)
        onesCount = 0
        for bit in binaryRep:
            if bit == '1':
                onesCount += 1

        return onesCount
        