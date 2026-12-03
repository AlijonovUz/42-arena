"""
Savol:
`n x m` o'lchamli `array` matritsasidagi barcha elementlarni chap yuqori
burchakdan boshlab spiral tartibda (o'ngga, pastga, chapga, yuqoriga)
aylanib, bir o'lchamli ro'yxat ko'rinishida qaytaring.

Javob / G'oya:
Matritsani tashqi qatlamdan ichkariga qarab qatlam-qavat aylanib
chiqamiz. Har bir qatlam uchun `start_row`, `end_row`, `start_col`,
`end_col` chegaralarini yuritib, 4 yo'nalish bo'ylab yurishdan oldin
bitta qator yoki ustun qolgan holatlarda takroriy o'qishning oldini
olamiz. Vaqt murakkabligi `O(n * m)`, natija ro'yxati uchun qo'shimcha
xotira murakkabligi `O(n * m)` (elementlar soniga teng).

Kod qanday ishlaydi:
- Bo'sh matritsa bo'lsa `[]` qaytariladi.
- `while start_row <= end_row and start_col <= end_col:` siklida:
  1. `start_row` qatorda `start_col` dan `end_col` gacha o'ngga yuriladi.
  2. `end_col` ustunda `start_row + 1` dan `end_row` gacha pastga yuriladi.
  3. `start_row < end_row` bo'lsa, `end_row` qatorda `end_col - 1` dan `start_col` gacha chapga yuriladi.
  4. `start_col < end_col` bo'lsa, `start_col` ustunda `end_row - 1` dan `start_row` dan yuqorigacha yuqoriga yuriladi.
- Har aylanish oxirida chegaralar ichkariga suriladi (`+ 1` / `- 1`).
"""


def spiralTraverse(array: list[list[int]]) -> list[int]:
    if not array or not array[0]:
        return []

    start_row = 0
    end_row = len(array) - 1

    start_col = 0
    end_col = len(array[0]) - 1

    result = []

    while start_row <= end_row and start_col <= end_col:
        for col in range(start_col, end_col + 1):
            result.append(array[start_row][col])

        for row in range(start_row + 1, end_row + 1):
            result.append(array[row][end_col])

        if start_row < end_row:
            for col in range(end_col - 1, start_col - 1, -1):
                result.append(array[end_row][col])

        if start_col < end_col:
            for row in range(end_row - 1, start_row, -1):
                result.append(array[row][start_col])

        start_row += 1
        end_row -= 1

        start_col += 1
        end_col -= 1

    return result


if __name__ == '__main__':
    assert spiralTraverse([]) == []
    assert spiralTraverse([[1, 2, 3, 4]]) == [1, 2, 3, 4]
    assert spiralTraverse([[1], [2], [3], [4]]) == [1, 2, 3, 4]
    assert spiralTraverse([[1, 2, 3, 4], [5, 6, 7, 8]]) == [1, 2, 3, 4, 8, 7, 6, 5]
    assert spiralTraverse([
        [1, 2, 3, 4],
        [12, 13, 14, 5],
        [11, 16, 15, 6],
        [10, 9, 8, 7],
    ]) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
    print("Barcha testlar o'tdi.")