"""
Savol:
Berilgan `n` butun soni uchun Paskal uchburchagining dastlabki `n` ta
qatorini hosil qiling. Har bir qator boshida va oxirida `1` turadi,
ichki elementlar esa yuqoridagi qatorda yonma-yon turgan ikki sonning
yig'indisiga teng bo'ladi.

Javob / G'oya:
Uchburchakni yuqoridan pastga qator-qator (`1` dan `n - 1` gacha)
quramiz (`O(n^2)` vaqt va xotira, chunki jami `1 + 2 + ... + n` ta
element hosil bo'ladi). Har bir yangi qatorni qurishda undan oldingi
oxirgi qatordan (`prev = result[-1]`) foydalanamiz.

Kod qanday ishlaydi:
- Agar `n <= 0` bo'lsa, bo'sh ro'yxat `[]` qaytariladi.
- `result = [[1]]` bilan birinchi qator boshlanadi.
- `for _ in range(1, n):` siklida:
  - `prev = result[-1]` orqali oxirgi tayyor qator olinadi.
  - `row = [1]` deb yangi qatorning boshi qo'yiladi.
  - Ichki `for` sikli `prev[i] + prev[i + 1]` yig'indilarni `row` ga
    qo'shib chiqadi.
  - `row.append(1)` bilan qator oxiriga `1` qo'shiladi va `row`
    `result` ga qo'shiladi.
"""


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