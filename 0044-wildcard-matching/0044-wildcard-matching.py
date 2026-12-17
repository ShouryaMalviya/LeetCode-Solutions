class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        i = j = 0          # Pointers for s and p
        star_idx = -1      # Most recent '*' position in p
        match_idx = 0      # Position in s matched when we saw that '*'

        while i < len(s):
            # Case 1: Characters match or pattern has '?'
            if j < len(p) and (p[j] == s[i] or p[j] == '?'):
                i += 1
                j += 1
            # Case 2: Pattern has '*', record its position and assume it matches 0 chars first
            elif j < len(p) and p[j] == '*':
                star_idx = j
                match_idx = i
                j += 1
            # Case 3: Mismatch, backtrack to the last '*' and let it absorb one more char
            elif star_idx != -1:
                j = star_idx + 1
                match_idx += 1
                i = match_idx
            # Case 4: Mismatch and no '*' to fall back on
            else:
                return False

        # Consume any remaining '*' in the pattern
        while j < len(p) and p[j] == '*':
            j += 1

        return j == len(p)