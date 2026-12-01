class Solution:

    def numDecodings(self, s: str) -> int:
        # 1- CHEKC ONE cahr range 1- 9
        # 2- chek to diogit rang 10-26
        result = []
        # one = []
        two = []
        num = ""
        dp = []
        # dp = [0 for x in range(len(s) + 1)]
        for _ in range(len(s) + 1):
            dp.append(0)
        print(dp)

        if s[0] == '0' and len(s) <= 2:
            return 0
        if s == '20' or s == '10':
            return 1
        # if s[1] == '0' and len(s) == 2:
        #     return 1
        for i in range(len(s) + 1):

            if 1 <= int(s[i]) <= 9:
                num += s[i]
            if s[i:i+2].startswith('0'):
                break
            if i + 1 < len(s):
                two_digti = int(s[i:i+2])
                # print(two_digti)
                if 10 <= two_digti < 27:
                    two.append(s[i:i+2])
                # one.append(s[i])

        # print(one)
        # print(two)

        result = [num] + two
        # result.append(two)
        # result.append(two)
        # print(num)
        # result.append(num)
        print(result)
        return len(result)


test = Solution()

print(test.numDecodings("2101"))

# 1 > 10

"""
the soltion that valid all case and need to undrestand it and git his
algo to be use it in the next future problem
"""
# def numDecodings(s):
# if not s:
# 	return 0

# dp = [0 for x in range(len(s) + 1)]

# # base case initialization
# dp[0] = 1
# dp[1] = 0 if s[0] == "0" else 1   #(1)

# for i in range(2, len(s) + 1):
# 	# One step jump
# 	if 0 < int(s[i-1:i]) <= 9:    #(2)
# 		dp[i] += dp[i - 1]
# 	# Two step jump
# 	if 10 <= int(s[i-2:i]) <= 26: #(3)
# 		dp[i] += dp[i - 2]
# return dp[len(s)]
