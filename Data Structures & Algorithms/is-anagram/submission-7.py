class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        

        if len(s) == len(t):
            sorted_string_s = ''.join(sorted(s))
            sorted_string_t = ''.join(sorted(t))

            return sorted_string_s == sorted_string_t

        else:
            return False


        