class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab=a*b//math.gcd(a,b)
        bc=b*c//math.gcd(b,c)
        ca=c*a//math.gcd(a,c)
        abc=ab*c//math.gcd(ab,c)
        left=1
        right=2*10**9
        while left<right:
            mid=(left+right)//2
            count=mid//a+mid//b+mid//c-mid//ab-mid//bc-mid//ca+mid//abc
            if count>=n: right=mid
            else: left=mid+1
        return left
            