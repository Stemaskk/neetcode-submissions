class Solution:
    def countSubstrings(self, s: str) -> int:
        
        count = len(s)

        for i in range(1, len(s)):
            
            evenCurr = i
            oddCurr = i + 1
            prev = i - 1
            even = True
            odd = True


            while prev >= 0 and evenCurr < len(s):
                if oddCurr > len(s) - 1:
                    odd = False

                if even and s[prev] == s[evenCurr]:
                    count += 1
                else:
                    even = False

                if odd and s[prev] == s[oddCurr]:
                    count += 1
                else:
                    odd = False

                prev -= 1
                oddCurr += 1
                evenCurr += 1

        return count