"""
Savol:
Berilgan `nums` ro'yxatidagi har bir element vertikal chiziq balandligini
bildiradi (`i` indeksda balandligi `nums[i]` bo'lgan chiziq). Ikki chiziq
va `x` o'qi hosil qiladigan idish sig'adigan maksimal suv hajmini (`area`)
toping.

Javob / G'oya:
Hozirgi yechim barcha mumkin bo'lgan `(i, j)` juftliklarini ikkita ichma-ich
sikl yordamida ko'rib chiqadi (`O(n^2)` vaqt, `O(1)` qo'shimcha xotira).
Har bir juftlik uchun eni `(j - i)` va balandligi `min(nums[i], nums[j])`
bo'lgan to'g'ri to'rtburchak yuzini hisoblab, eng kattasini saqlab boramiz.

Kod qanday ishlaydi:
- `area` boshida `0` qilib olinadi.
- Tashqi `for` sikli chap chiziq indeksini (`i`), ichki `for` sikli esa
  undan keyingi o'ng chiziq indeksini (`j`) tanlaydi.
- Har bir `(i, j)` juftlikda `min(nums[i], nums[j]) * (j - i)` hisoblanadi
  va `area` shu qiymatdan katta bo'lsa yangilanadi.
- Barcha juftliklar tekshirilgach, maksimal `area` qaytariladi.
"""


def max_area(nums: list) -> int:
    area = 0
    for i in range(0, len(nums)):
        for j in range(i + 1, len(nums)):
            area = max(area, min(nums[i], nums[j]) * (j - i))
    return area


if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    print("Barcha testlar o'tdi.")