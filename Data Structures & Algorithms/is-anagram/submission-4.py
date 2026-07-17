class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        # all_s = {}
        # for char_s in s:
        #     if char_s not in all_s:
        #         all_s[char_s] = 1
        #     else:
        #         all_s[char_s] += 1
        
        # print(all_s)
        # for char_t in t:
        #     if char_t in all_s:
        #         all_s[char_t] -= 1
        #         if all_s[char_t] == 0:
        #             del all_s[char_t]
        # print(all_s)
        
        # if not all_s:
        #     return True
        # return False
        s_count = [0] * 26
        # t_count = [0] * 26
        for c in s:
            s_count[ord(c) - ord('a')] += 1
        
        for c in t:
            s_count[ord(c) - ord('a')] -= 1
            if s_count[ord(c) - ord('a')] < 0:
                return False
        return True