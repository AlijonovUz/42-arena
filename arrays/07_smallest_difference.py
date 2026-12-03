"""
Savol:
Ikkita butun sonli ro'yxat (`array_one` va `array_two`) berilgan. Har bir
ro'yxatdan bittadan son olib, ular orasidagi absolyut farq (`|a - b|`)
eng kichik bo'ladigan juftlikni `[a, b]` ko'rinishida qaytaring.

Javob / G'oya:
Avval ikkala ro'yxatni o'sish tartibida saralaymiz, so'ngra ikkita ko'rsatkich
(`index_one` va `index_two`) yordamida bir o'tishda farqlarni solishtiramiz.
Farqni kichiklashtirish uchun doimo kichikroq qiymatga ega ko'rsatkichni
oldinga suramiz (chunki kattaroq sonni surish farqni yanada oshirishi mumkin).

Kod qanday ishlaydi:
- `array_one` va `array_two` saralanadi, `smallest_diff` boshida `inf` qilib olinadi.
- Har qadamda `first_num` va `second_num` orasidagi `diff` hisoblanadi.
- Agar `diff == 0` bo'lsa, bundan kichik farq bo'lmaydi — darhol juftlik qaytariladi.
- `diff < smallest_diff` bo'lsa, eng kichik farq va `smallest_pair` yangilanadi.
- `first_num < second_num` bo'lsa `index_one += 1`, aks holda `index_two += 1` qilinadi.
"""


def smallest_difference(array_one: list, array_two: list) -> list:
    array_one.sort()
    array_two.sort()

    index_one = 0
    index_two = 0

    smallest_diff = float("inf")
    smallest_pair = []

    while index_one < len(array_one) and index_two < len(array_two):
        first_num = array_one[index_one]
        second_num = array_two[index_two]

        diff = abs(first_num - second_num)

        if diff == 0:
            return [first_num, second_num]
        if diff < smallest_diff:
            smallest_diff = diff
            smallest_pair = [first_num, second_num]

        if first_num < second_num:
            index_one += 1
        else:
            index_two += 1

    return smallest_pair


if __name__ == "__main__":
    assert smallest_difference([-1, 5, 10, 20, 28, 3], [26, 134, 135, 15, 17]) == [28, 26]
    assert smallest_difference([10, 20, 30], [25, 20, 5]) == [20, 20]
    print("Barcha testlar o'tdi.")