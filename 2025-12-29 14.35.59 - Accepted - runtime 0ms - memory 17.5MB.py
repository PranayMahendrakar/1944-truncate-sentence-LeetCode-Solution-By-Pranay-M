class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        # Split and take first k words
        # Time: O(n), Space: O(n)
        return ' '.join(s.split()[:k])