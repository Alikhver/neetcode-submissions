class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        self.generatePrimes()

        hash_to_words_dict = {}

        for s in strs:
            s_hash = self.calculate_hash(s)
            hash_to_words_dict.setdefault(s_hash, []).append(s)

        return list(hash_to_words_dict.values())

    def calculate_hash(self, s: str) -> int:
        hash = 1

        for c in s:
            prime_idx = ord(c) - ord('a')
            hash *= self.__primes__[prime_idx]
    
        return hash


    def generatePrimes(self) -> None:
        primes = []
        candidate = 2

        while len(primes) < 26:
            if all(candidate % p != 0 for p in primes if p * p <= candidate):
                primes.append(candidate)
            candidate += 1
        
        self.__primes__ = primes