class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       
        numsCountSet = defaultdict(int)
        kCountSet = defaultdict(list)
        fOutput = []

        # pego os count
        for num in nums:
            numsCountSet[num] += 1


        for t, v in numsCountSet.items():
            kCountSet[v].append(t)
            
        descendendingCountKeys = sorted(kCountSet, reverse=True)

        for t in descendendingCountKeys:
            for v in kCountSet[t]:
                if k==0:
                    break
                fOutput.append(v)   
                k-=1
        
        return fOutput