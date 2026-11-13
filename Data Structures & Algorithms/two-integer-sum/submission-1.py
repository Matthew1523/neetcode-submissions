class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # t = target e i = indice e j = i+1
        # 1. x = diferenca entre target e indice
        # 2. procuro se existe o elemento diferenca
            # se houver adiciono os seus index
            # senao, passo pro proximo
        # 3. retornar indices mais proximo de zero
        valide_sums = []

        i=0
        j=0
        global sum_ij

        while i<len(nums):
            for j in range(i+1, len(nums)):
                sum_ij = nums[i] + nums[j]
                if sum_ij == target:
                    valide_sums += [[i,j]]
                    break

                else:
                    continue
            
            if sum_ij == target:
                break

            i += 1
                

        return valide_sums[0]