class Solution:
    def secondHighest(self, s: str) -> int:
        """ digits = []

        for ch in s:
            if ch.isdigit():
                if int(ch) not in digits:
                    digits.append(int(ch))

        digits.sort(reverse = True)

        if len(digits) >= 2:
            return digits[1]
        
        return -1 

        digits = set()

        for ch in s:
            if ch.isdigit():
                digits.add(int(ch))

        digits = sorted(digits, reverse = True)

        if len(digits) < 2:
            return -1
        
        return digits[1] 

        first = -1
        second = -1

        for ch in s:
            if ch.isdigit():
                num = int(ch)

                if num > first:
                    second = first
                    first = num

                elif num < first and num > second:
                    second = num

        return second """

        digits = sorted(set(int(ch) for ch in s if ch.isdigit()))

        if len(digits) < 2:
            return -1
        
        return digits[-2]