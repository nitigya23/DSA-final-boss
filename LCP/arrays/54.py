def spiral(matrix):
    if not matrix or not matrix[0]:
        return

    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        # 1st row (left -> right)
        for j in range(left, right + 1):
            print(matrix[top][j], end=' ')
        top += 1

        # last col (top -> bottom)
        for i in range(top, bottom + 1):
            print(matrix[i][right], end=' ')
        right -= 1

        # last row (right -> left) — guard prevents re-printing a single remaining row
        if top <= bottom:
            for j in range(right, left - 1, -1):
                print(matrix[bottom][j], end=' ')
            bottom -= 1

        # 1st col (bottom -> top) — guard prevents re-printing a single remaining col
        if left <= right:
            for i in range(bottom, top - 1, -1):
                print(matrix[i][left], end=' ')
            left += 1


matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
spiral(matrix)