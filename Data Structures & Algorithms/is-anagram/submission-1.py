class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sorted_string_s = ''.join(sorted(s))
        sorted_string_t = ''.join(sorted(t))

        if len(sorted_string_s) == len(sorted_string_t):
            for x in range(len(sorted_string_s)):
                if sorted_string_s[x] == sorted_string_t[x]:
                    continue
                else:
                    return False

            return True
                
        
        else:
            return False



        