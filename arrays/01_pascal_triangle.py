def pascal_triangle(n: int) -> list:
    if n <= 0:
        return []

    result = [[1]]
    for _ in range(1, n):
        prev = result[-1]
        row = [1]
        for i in range(0, len(prev) - 1):
            row.append(prev[i] + prev[i + 1])
        row.append(1)
        result.append(row)

    return result


if __name__ == "__main__":
    assert pascal_triangle(0) == []
    assert pascal_triangle(1) == [[1]]
    assert pascal_triangle(5) == [
        [1],
        [1, 1],
        [1, 2, 1],
        [1, 3, 3, 1],
        [1, 4, 6, 4, 1],
    ]
    print("Barcha testlar o'tdi.")
