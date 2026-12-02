class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dd = defaultdict(list)
        for word in strs:
            arr = [0]*26
            for ch in word:
                arr[ord(ch) - ord('a')] += 1
            dd[tuple(arr)].append(word)
        return list(dd.values())
