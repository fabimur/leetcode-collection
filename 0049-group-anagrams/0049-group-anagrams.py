class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagram_dict = defaultdict(list)

        for s in strs:
            sorted_s = sorted(s)
            sorted_s = "".join(sorted_s)
            anagram_dict[sorted_s].append(s)

        return list(anagram_dict.values())
        