class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for n in nums:
            freq[str(n)] = 1 + freq.get(str(n),0)

        res = sorted(freq,key=lambda x:int(freq[x]),reverse=True)
        print(res[:k])
        return res[:k]
        