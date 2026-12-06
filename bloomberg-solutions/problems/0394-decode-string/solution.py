class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for i in range(len(s)):
            if s[i] == "]":
                decoded_string = []
                # get the encoded string
                while stack[-1] != "[":
                    decoded_string.append(stack.pop())
                # pop [ from the stack
                stack.pop()
                base = 1
                k = 0
                # get the number k
                while stack and stack[-1].isdigit():
                    k = k + int(stack.pop()) * base
                    base *= 10
                # decode k[decodedString], by pushing decodedString k times into stack
                while k != 0:
                    for j in range(len(decoded_string) - 1, -1, -1):
                        stack.append(decoded_string[j])
                    k -= 1
            # push the current character to stack
            else:
                stack.append(s[i])

        # get the result from stack
        return "".join(stack)
