from typing import List
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        n,m=len(s),len(p)
        if n<m:
            return []
        result=[]
        p_count=[0]*26
        window_count=[0]*26
        for ch in p:
            p_count[ord(ch)-ord('a')]+=1
        for i in range(n):
            window_count[ord(s[i])-ord('a')]+=1
            if i>=m:
                window_count[ord(s[i-m])-ord('a')]-=1
            if i >= m - 1:
                if p_count==window_count:
                    result.append(i-m+1)






if __name__=="__main__":
    s ="abacbabc"
    p="abc"
    result=Solution().findAnagrams(s,p)
    print(result)
                    
            
            