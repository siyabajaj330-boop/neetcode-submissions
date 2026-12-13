class Solution:
    def numOnes(self, n: int) -> int:
        numOnes = 0
        # O(logn) worst case, if all bits are 1s
        while n:
            n = n & (n-1)
            numOnes += 1

        return numOnes

    def countBits(self, n: int) -> List[int]:

        # 5 = 0101
        # 4 = 0100
        # 3 = 0011
        # 2 = 0010
        # 1 = 0001
        # 0 = 0000
        
        #starting from 0, add 1
        # for each intermeddiate number, 
        # check if log2(num) is an integer 
        # if so, we only need 1 one 
        # if not, take the floor of log2(num). if this number is > 0, 
        # add 1 for this, and then for the difference, (num - math.floor(log2(num))), we need res[difference] more 1s 

        res = [0]
        for i in range (1, n + 1):
            numOnes = 0
            logAmount = math.log2(i)
            if logAmount == math.floor(logAmount):
                numOnes = 1
            else:
                if math.floor(logAmount) > 0:
                    numOnes += 1
                diff = i - 2**(math.floor(logAmount))
                numOnes += res[diff]

            res.append(numOnes)
        
        return res


