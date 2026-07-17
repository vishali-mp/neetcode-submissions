class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        str_dict = defaultdict(int)
        # print(str_dict)
        for ch in s:
            str_dict[ch] += 1
        # print(str_dict)
        for ch in t:
            str_dict[ch] -=1
            if str_dict[ch] == 0:
                del str_dict[ch]
        return not str_dict

        