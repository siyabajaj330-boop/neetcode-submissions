class Solution:
    def getSum(self, a: int, b: int) -> int:

        # we're basically coding a traditional hardware adder 
        # i think this is a carry lookahead adder

        # basically, for each bit, starting from the right, 
        # we have bit 1, A, bit 2, B, a carry in, cIN
        # we calculate the sum as (A ^ B) ^ cIN
        # and the carry out, cOUT (which will be cIN for the next iteration)
        # as (A & B) | ((A ^ B) & cIN)

        binary = ""
        
        cIN = 0
        for i in range (32):
            aBit = a & 1
            bBit = b & 1
            s = (aBit ^ bBit) ^ cIN
            cIN = (aBit & bBit) | ((aBit ^ bBit) & cIN) # (this is cOUT)
            binary = str(s) + binary
            a = a >> 1
            b = b >> 1

        res = 0
        for i in range(32):
            res |= (int(binary[i])) << (31 - i)

        if (res > 0x7FFFFFFF): # is the res > int_max? (overflow occured)
            res = ~(res ^ 0xFFFFFFFF)
        #print(bin(res), bin(-20))
        return res





        
        