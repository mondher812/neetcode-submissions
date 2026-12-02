class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        cur = set()
        max_l = 0
        for r in range(len(s)):
            if s[r] not in cur:
                cur.add(s[r])
            else:
                max_l = max(max_l,r-l)
                while s[r] in cur:
                    cur.remove(s[l])
                    l+=1
                cur.add(s[r])
        max_l = max(max_l,len(s)-l)

        return max_l

                
                

                


