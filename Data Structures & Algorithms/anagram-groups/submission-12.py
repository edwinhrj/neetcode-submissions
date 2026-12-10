class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # dictionary
        # key is the anagram itself, value is the individual strings
        # key is the sorted string
        from collections import defaultdict
        d = defaultdict(list)
        for s in strs:
            a = str(sorted(s))
            d[a].append(s)
        return list(d.values())
