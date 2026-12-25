class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq={}
        if len(s)!=len(t):
            return False
        else:
            for i in range(len(s)):
                if s[i] in freq:
                    freq[s[i]]+=1
                else:
                    freq[s[i]]=1
            freq1={}
            for i in range(len(t)):
                if t[i] in freq1:
                    freq1[t[i]]+=1
                else:
                    freq1[t[i]]=1
        if freq==freq1:
            return True 
        else:
            return False