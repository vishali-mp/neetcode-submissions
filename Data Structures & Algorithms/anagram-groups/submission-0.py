class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)
        for word in strs:
            count = [0] * 26
            # print(count)
            for c in word:
                count[ord(c) - ord('a')] += 1
            anagram_map[tuple(count)].append(word)
            
            # print(anagram_map)
        return anagram_map.values()

        