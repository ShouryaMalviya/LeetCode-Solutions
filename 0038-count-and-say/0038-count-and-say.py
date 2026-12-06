class Solution:
    def countAndSay(self, n: int) -> str:
        # Base case for n = 1
        current = "1"
        
        # Build the sequence iteratively n - 1 times
        for _ in range(n - 1):
            next_seq = []
            i = 0
            
            while i < len(current):
                count = 1
                # Count consecutive identical characters
                while i + 1 < len(current) and current[i] == current[i + 1]:
                    count += 1
                    i += 1
                
                # Append count followed by the character
                next_seq.append(f"{count}{current[i]}")
                i += 1
                
            current = "".join(next_seq)
            
        return current