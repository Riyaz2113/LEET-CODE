class Solution:
    def replaceDigits(self, s: str) -> str:
        L1=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        string1=""
        for i in range(len(s)):
            if i%2==0:
                string1+=s[i]
            else:
                 temp = L1.index(s[i-1])
                 shift = int(s[i])
                 string1 += L1[temp + shift]
        
        return string1