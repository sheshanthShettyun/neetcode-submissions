class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        Freq = {}

        for i in nums:
            Freq[i] = Freq.get(i,0)+1

        sorted_pairs = sorted(
            Freq.items(),
            key = lambda pair : pair[1],
            reverse = True
        )

        result = []

        for pair in sorted_pairs[:k]:
            result.append(pair[0])

        return result

   

        