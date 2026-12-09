class Solution:

    _primes: List[int]

    def __init__(self):
        Solution.generatePrimes()

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_to_words_dict = {}

        for s in strs:
            s_hash = Solution.calculate_hash(s)
            hash_to_words_dict.setdefault(s_hash, []).append(s)

        return list(hash_to_words_dict.values())

    @staticmethod
    def calculate_hash(s: str) -> int:
        signature = 1

        for c in s:
            prime_idx = ord(c) - ord('a')
            signature *= Solution._primes[prime_idx]
    
        return signature

    @staticmethod
    def generatePrimes() -> None:
        primes = []
        candidate = 2

        while len(primes) < 26:
            if all(candidate % p != 0 for p in primes if p * p <= candidate):
                primes.append(candidate)
            candidate += 1
        
        Solution._primes = primes