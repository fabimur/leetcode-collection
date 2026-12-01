class Solution:
    def groupAnagrams(self, strs):
        anagram_dict = defaultdict(list)

        for w in strs:
            sorted_w = "".join(sorted(w))
            anagram_dict[sorted_w].append(w)
        return list(anagram_dict.values())