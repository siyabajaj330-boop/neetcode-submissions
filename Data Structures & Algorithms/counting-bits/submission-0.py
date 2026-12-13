class Solution:
    def numOnes(self, n: int) -> int:
        numOnes = 0
        while n:
            n = n & (n-1)
            numOnes += 1

        return numOnes

    def countBits(self, n: int) -> List[int]:
        
        res = []
        for i in range (n, -1, -1):
            res.append(self.numOnes(i))

        res.reverse()
        return res 

