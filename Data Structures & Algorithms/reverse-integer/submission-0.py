class Solution:
    def reverse(self, x: int) -> int:
        # res = 0        

        # for i in range(32):
        is_neg = False
        if x < 0:
            is_neg = True
            x = str(x)
            x = x[1:][::-1]
        else:
            x = str(x)
            x = x[::-1]
        if is_neg:
            res = int("-" + x)
        else:
            res = int(x)
        if abs(res) > 2**31:
            return 0
        return res