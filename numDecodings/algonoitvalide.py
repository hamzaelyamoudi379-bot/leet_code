class Solution:
    def letter_to_number(self, char):
        # Converts 'A'-'Z' to 1-26 or 'a'-'z' to 1-26
        return ord(char.upper()) - ord('A') + 1

    def numDecodings(self, s: str) -> int:
        char = 'A'
        hold_result = {}
        dicde_part = []

        for i in range(1, 27):
            self.letter_to_number(char)

            # ascii_char = chr(ord(str(x)))
            # num_chr = chr(ord(str(i)))
            num_chr = str(i)
            hold_result[num_chr] = char
            char = chr(ord('A') + i)

        # str(my_dict).replace("\\n", "\n")
        # print(str(hold_result).replace(",", "\n\n"))
        try:
            for i in range(len(s)):
                # print("s[i] :", s[i])
                # print("vale", hold_result[str(s[i])])

                if int(s[0]) == 0 and len(s) == 2:
                    print(len(dicde_part))
                    return 0
                if s[i] in hold_result.keys():
                    # print("s[i] :", s[i], "\nvale",  hold_result.values())
                    dicde_part.append(hold_result[s[i]])
                if str(s[:2]) in hold_result.keys():
                    dicde_part.append(hold_result[s[:2]])
                if str(s[1:]) in hold_result.keys():
                    dicde_part.append(hold_result[s[1:]])

                # else:
                #     print("not enter")
            print(dicde_part)

        except Exception as e:
            print("error", e)
        return len(dicde_part)


test_class = Solution()
s = "27"
test_class.numDecodings(s)
