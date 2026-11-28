# Definition for a pair.
class Pair:
    def __init__(self, key: int, value: str):
        self.key = key
        self.value = value

class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        final_results = []
        for n in range(len(pairs)):
            isAntecessorGreater = pairs[n-1].key > pairs[n].key

            if isAntecessorGreater:
                while pairs[n-1].key > pairs[n].key and n>0:
                    aux = pairs[n]
                    pairs[n] = pairs[n-1]
                    pairs[n-1] = aux
                    
                    n -= 1

                final_results += [pairs.copy()]
                        

            else:
                final_results += [pairs.copy()]
                continue
                
          
                    


        return final_results
