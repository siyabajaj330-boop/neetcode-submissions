class Solution:
    def reverseBits(self, n: int) -> int:
        binaryRep = ""
        
        for i in range (32):
            if n & 1:
                binaryRep += "1"
            else:
                binaryRep += "0"
            n = n >> 1

        res = 0
        for i in range (32):
            res |= int(binaryRep[i]) << (31 - i)

        return res


