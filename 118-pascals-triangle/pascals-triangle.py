class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        hash ={}
        hash[0] = [1]
        hash[1] = [1, 1]
        

        if numRows > 2:
            for i in range(2, numRows):
                x = []
                for j in range(len(hash[i-1])-1):
                    x.append(hash[i-1][j] + hash[i-1][j+1])
                hash[i] = [1] + x + [1]
        elif numRows == 2:
            return [[1],[1,1]]
        else:
            return [[1]]
        y = []

        for i in range(len(hash)):
            y.append(hash[i])
        return y

            

        