class Solution:
    def isPalindrome(self, s: str) -> bool:
        alnum_str = ''

        for c in s:
            if c.isalnum():
                alnum_str += c.lower()

        return alnum_str == alnum_str[::-1]