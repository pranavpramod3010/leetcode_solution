class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        count=0
        last=0
        for c in s:
            if c == ' ':
                if count != 0:
                    last=count
                count=0
            else:
                count+=1
        if count!=0:
            last=count
        return last        
        