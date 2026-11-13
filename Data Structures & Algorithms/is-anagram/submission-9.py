import gc
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) == len(t):
            sorted_string_s = ''.join(sorted(s))
            sorted_string_t = ''.join(sorted(t))


            if sorted_string_s == sorted_string_t:
                del sorted_string_s
                del sorted_string_t
                gc.collect()
                return True
            else:
                del sorted_string_s
                del sorted_string_t
                gc.collect()
                return False

        else:
            del s
            del t
            gc.collect()
            return False


        