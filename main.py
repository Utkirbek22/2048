def create_board():
    matrix = []
    for i in range(4):
        row = []
        for j in range(4):
            row.append(0)
        matrix.append(row)
    return matrix


def board(matr):
    for row in matr:
        print(*row)

matr = create_board()
board(matr)