class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join([f"{len(s)}#{s}" for s in strs])

    def decode(self, s: str) -> List[str]:
        print("printing s: ", s)
        p = 0 
        
        result = []

        while p < len(s):
            length_digits = []

            while p < len(s) and s[p] != '#':
                length_digits.append(s[p])
                p += 1
            
            p+= 1

            length = int("".join(length_digits))
            print("Parsed length: ", length)
            
            str_chars = []
            while p < len(s) and length > 0:
                str_chars.append(s[p])
                p += 1
                length -= 1

            print("Parsed str: ", str_chars)

            result.append("".join(str_chars))

        return result
