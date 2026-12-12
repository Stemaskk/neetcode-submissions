class Solution:
    def hammingWeight(self, n: int) -> int:
        divider = 1
        count = 0
        
        while divider < n:
            divider *= 2

        while n != 0:
            if divider <= n:
                n -= divider
                count += 1
                
            divider /= 2

        return count
