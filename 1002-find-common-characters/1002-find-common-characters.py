class Solution:
    def commonChars(self, words: list[str]) -> list[str]:
        result = []

        for cc in set(words[0]):
            min_count = min(word.count(cc) for word in words)

            for i in range(min_count):
                result.append(cc)

        return result
         