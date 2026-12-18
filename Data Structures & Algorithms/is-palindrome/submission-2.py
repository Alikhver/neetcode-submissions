class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        s = s.lower()

        while left < right:
            print(ord('0'))
            while not self.isAlphanumeric(s[left]) and left < right:
                left +=1

            while not self.isAlphanumeric(s[right]) and left < right:
                right -= 1
            
            if s[left] != s[right]:
                print(s[left], " not equal", s[right])
                return False
            

            print(s[left], "equals", s[right])
            left += 1
            right -= 1
        
        
        return True

    def isAlphanumeric(self, c: str) -> bool:
        ordinal = ord(c)

        if (ord('a') <= ordinal and ordinal <= ord('z')) or (ord('0') <= ordinal and ordinal <= ord('9')):
            return True
        else:
            return False

        