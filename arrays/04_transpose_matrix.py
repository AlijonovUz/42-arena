"""
Savol:
Berilgan ikki o'lchovli `matrix` (qator va ustunlardan iborat ro'yxat) ni
transpozitsiya qiling — ya'ni satrlarini ustunlarga, ustunlarini esa
satrlarga aylantirib, yangi matritsa qaytaring.

Javob / G'oya:
Yangi matritsaning har bir satri asl matritsaning bitta ustuniga (`col`)
teng bo'ladi. Agar `matrix` bo'sh (`[]`) bo'lsa, darhol `[]` qaytaramiz.
Aks holda, tashqi `for` sikli har bir ustun (`col`) ni tanlaydi, ichki
`for` sikli esa shu ustundagi barcha satr (`row`) elementlarini bitta
yangi ro'yxatga (`new_row`) yig'ib, `result` ga qo'shadi (`O(R * C)` vaqt).

Kod qanday ishlaydi:
- `len(matrix) == 0` bo'lsa, `[]` qaytariladi.
- `rows = len(matrix)` va `cols = len(matrix[0])` aniqlanadi.
- Tashqi sikl `col` ni `0` dan `cols - 1` gacha yuritadi.
- Har bir `col` uchun `new_row = []` ochilib, ichki sikl `row` ni `0` dan
  `rows - 1` gacha yuritadi va `matrix[row][col]` ni `new_row` ga qo'shadi.
- Ichki sikl tugagach, `new_row` to'liq bitta ustunni ifodalaydi va `result`
  ga qo'shiladi.
"""


def transpose_matrix(matrix: list) -> list:
    if len(matrix) == 0:
        return []

    rows = len(matrix)
    cols = len(matrix[0])
    result = []

    for col in range(cols):
        new_row = []
        for row in range(rows):
            new_row.append(matrix[row][col])
        result.append(new_row)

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