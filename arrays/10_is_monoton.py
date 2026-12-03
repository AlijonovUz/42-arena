"""
Savol:
Butun sonlardan iborat `array` berilgan. Massiv monoton bo'lsa `True`,
bo'lmasa `False` qaytaring. Massiv monoton deyiladi, agar uning
elementlari chapdan o'ngga qarab oshib borsa (yoki teng kelsa)
yoxud kamayib borsa (yoki teng kelsa). Bo'sh yoki bitta elementli
massiv monoton hisoblanadi.

Javob / G'oya:
Massivni bir marta aylanib o'tamiz (`O(n)` vaqt, `O(1)` xotira) va
ikkita taxminni kuzatamiz:
- `is_non_decreasing`: hech bir joyda o'sish buzilmagan (`array[i] >= array[i - 1]`)
- `is_non_increasing`: hech bir joyda kamayish buzilmagan (`array[i] <= array[i - 1]`)
Agar ikkalasi ham `False` bo'lsa, massiv monoton emas.

Kod qanday ishlaydi:
- `is_non_increasing = True` va `is_non_decreasing = True` bilan boshlanadi.
- `for i in range(1, len(array)):` siklida har bir qo'shni juftlik tekshiriladi:
  - `array[i] > array[i - 1]` bo'lsa, `is_non_decreasing = False`
  - `array[i] < array[i - 1]` bo'lsa, `is_non_increasing = False`
- Yakunda `is_non_increasing or is_non_decreasing` qaytariladi.
"""


def isMonotonic(array: list) -> bool:
    is_non_increasing = True
    is_non_decreasing = True

    for i in range(1, len(array)):
        if array[i] > array[i - 1]:
            is_non_decreasing = False

        if array[i] < array[i - 1]:
            is_non_increasing = False

    return is_non_increasing or is_non_decreasing


if __name__ == '__main__':
    assert isMonotonic([]) is True
    assert isMonotonic([5]) is True
    assert isMonotonic([-1, -5, -10, -1100, -1100, -1101, -1102, -9001]) is True
    assert isMonotonic([1, 2, 2, 4, 7]) is True
    assert isMonotonic([1, 3, 2]) is False
    print("Barcha testlar o'tdi.")