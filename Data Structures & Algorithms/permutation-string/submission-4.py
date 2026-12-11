class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # sorted(s1) = [a, b, c]
        # fix sliding window of size = len(s1) -> string slice each partition then compare sorted(partition) == sorted(s1)
        check = sorted(s1)
        for i in range(len(s2)):
            partition = s2[i:i + len(s1)]
            if sorted(partition) == check:
                return True
        return False
