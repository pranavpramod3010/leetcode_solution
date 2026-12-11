class Solution:
    def reverseString(self, s: list[str]) -> None:
        r=len(s)
        for i in range(r // 2):
            temp=s[i]
            s[i]=s[r-1-i]
            s[r-1-i]=temp
       
        
        