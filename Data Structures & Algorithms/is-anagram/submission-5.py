class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        

        if len(s) == len(t):
            sorted_string_s = ''.join(sorted(s))
            sorted_string_t = ''.join(sorted(t))
            
            for x in range(len(sorted_string_s)):
                if sorted_string_s[x] == sorted_string_t[x]:
                    continue
                else:
                    return False
            return True
                
        
        else:
            return False



        