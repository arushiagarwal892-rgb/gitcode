class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        matrix1 = [row[:] for row in matrix]
        for i in range (0,len(matrix)):
            for j in range (0,len(matrix[0])):
                if matrix[i][j]==0:
                    for k in range (0,len(matrix)):
                        matrix1[k][j]=0
                    for k in range (0,len(matrix[0])):
                        matrix1[i][k]=0
        for i in range(len(matrix)):
            matrix[i][:] = matrix1[i]