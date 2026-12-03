def transpose_matrix(matrix: list) -> list:
    if len(matrix) == 0:
        return []

    result = []
    for col in range(len(matrix[0])):
        result.append([matrix[row][col] for row in range(len(matrix))])

    return result


if __name__ == "__main__":
    assert transpose_matrix([]) == []
    assert transpose_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [
        [1, 4, 7],
        [2, 5, 8],
        [3, 6, 9],
    ]
    assert transpose_matrix([[1, 2], [3, 4], [5, 6]]) == [
        [1, 3, 5],
        [2, 4, 6],
    ]
    print("Barcha testlar o'tdi.")
