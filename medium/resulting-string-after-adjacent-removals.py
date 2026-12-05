class Solution:
    def resultingString(self, s: str) -> str:
        # its a stack bruh not a queue

        res = []

        for c in s:
            # empty stack
            if not res:
                res.append(c)
                continue
            
            diff = abs(ord(c) - ord(res[-1]))
            if diff == 1 or diff == (ord('z')-ord('a')):
                res.pop()
            else:
                res.append(c)
        
        return "".join(res)