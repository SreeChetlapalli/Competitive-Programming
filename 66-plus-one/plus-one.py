class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        y = [1]

        for i in range(len(digits)):
            digits[-1-i]+=1
            if digits[-1-i] <= 9:
                return digits
            elif digits[-1-i] == digits[0] and digits[-1-i] > 9:
                digits[-1-i] = 0
                return y + digits
            else:
                digits[-1-i] = 0

        