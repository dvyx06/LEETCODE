class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        value=0
        n = len(digits)
        for i in range(n):
            value += digits[i]*10**(n-i-1)
        value +=1
        n=len(str(value))
        sol=list([])
        i=0
        while i<n:
            c = value//(10**(n-i-1))%10
            sol.append(c)
            i += 1
        return sol   
        
