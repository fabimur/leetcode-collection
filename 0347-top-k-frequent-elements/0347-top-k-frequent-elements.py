class Solution:
    def topKFrequent(self, nums, k):
        freq = defaultdict(int)
        for n in nums:
            freq[n] += 1

        sorted_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        sorted_elements = [element for element, count in sorted_items]

        return sorted_elements[:k]