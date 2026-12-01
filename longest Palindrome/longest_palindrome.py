class Solution:
    def longestPalindrome(self, s: str) -> str:
        left = 0
        right = 0
        n = len(s)
        longist = ""
        for i in range(n):
            while left >= 0 and right <= n and s[left] == s[right]:
                left -= 1
                right += 1

        return s[left + 1 : right]


s = "cbbd"
x = Solution()

print(x.longestPalindrome(s))
