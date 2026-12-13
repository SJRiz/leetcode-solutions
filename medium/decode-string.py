class Solution:
    def decodeString(self, s: str) -> str:
        # im not sure if this will TLE tbh
        # for every opening bracket beside a number, find the proper closing bracket
        # idk if doing this recrusively will tle  tho, recursion would help a lot for this
        # or actually we could do one pass to first count where each open bracket matches a closed bracket
        # every new bracket is a layer of strings, pop from the layer after we find a matching thing lol

        bracket_stack = []
        layer = []
        res = []

        def search_for_num(bracket_idx):
            # look backwards to build the number, note the integer is [1, 300], so just look back within 3 idx
            the_num = []
            for i in range(1, 4):
                if bracket_idx - i >= 0 and s[bracket_idx - i].isnumeric():
                    the_num.append(s[bracket_idx-i])
                else:
                    break
            return int("".join(the_num[::-1]))
            

        for i in range(len(s)):
            c = s[i]
            if c.isalpha():
                if layer:
                    layer[-1].append(c)
                else:
                    res.append(c)
            elif c == "[":
                n = search_for_num(i)
                bracket_stack.append(n)
                layer.append([])
            elif c == "]":
                multiply = bracket_stack.pop()
                curr_layer = layer.pop()
                new = multiply*curr_layer
                if layer:
                    for c2 in new:
                        layer[-1].append(c2)
                else:
                    for c2 in new:
                        res.append(c2)

        return "".join(res)