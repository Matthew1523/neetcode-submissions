class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ''

        elif len(strs)>0:
            n = ''
            for s in strs:
                n += str(len(s))+'#'+s

            return n


    def decode(self, s: str) -> List[str]:

        if len(s)=='':
            return []

        else:
            decoded_string = []
            i = 0
            while i<=len(s)-1:
                c = ''
                n = ''
                
                while c!='#' and i<=len(s)-1:
                    c = s[i]
                    n+=c
                    i+=1
                
                if c == '#':
                    fc = int(n[:-1])
                    decoded_string.append(s[i:i+fc])
                    i = i+fc
                    
            return decoded_string
                            
                

            
