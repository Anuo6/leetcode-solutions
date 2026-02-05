class Solution(object):
    def myAtoi(self, s):
        s = s.strip()
        if not s:
            return 0

        sign = 1
        if s[0] == '+':
            s = s[1:]
        elif s[0] == '-':
            sign = -1
            s = s[1:]
        res = 0
        int_max = 2**31 - 1
        int_min = -2**31

        for i in range(len(s)):
            if s[i].isdigit():
                d = int(s[i])
                if res > (int_max - d) // 10:
                    return int_max if sign == 1 else int_min
                res = res * 10+d
            else:
                break
        return res * sign