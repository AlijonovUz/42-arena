"""
Savol:
Berilgan butun sonli `array` va `target_sum` qiymati uchun, yig'indisi
`target_sum` ga teng bo'lgan barcha noyob uchliklarni (o'sish tartibida)
topib, ro'yxat ko'rinishida qaytaring.

Javob / G'oya:
Avval `array` ni o'sish tartibida saralaymiz. Keyin har bir `i` elementni
birinchi son sifatida mahkamlab, qolgan qismda ikkita ko'rsatkich (`left` va
`right`) yordamida kerakli yig'indini izlaymiz. Massiv saralangan bo'lgani
uchun yig'indi kichik bo'lsa `left` ni o'ngga, katta bo'lsa `right` ni chapga
suramiz (`O(n^2)` vaqt).

Kod qanday ishlaydi:
- `array.sort()` orqali ro'yxat o'sish tartibida saralanadi.
- Tashqi `for` sikli `i` indeksdagi sonni tanlaydi; `left = i + 1`, `right = len(array) - 1`.
- Ichki `while left < right` siklida `current_sum = array[i] + array[left] + array[right]`
  hisoblanadi:
  - `current_sum == target_sum` bo'lsa, uchlik `result` ga qo'shilib, `left += 1` va `right -= 1` qilinadi.
  - `current_sum < target_sum` bo'lsa, yig'indini oshirish uchun `left += 1` qilinadi.
  - `current_sum > target_sum` bo'lsa, yig'indini kamaytirish uchun `right -= 1` qilinadi.
"""


def three_number_sum(array: list, target_sum: int) -> list:
    array.sort()

    result = []
    for i in range(0, len(array)):
        left = i + 1
        right = len(array) - 1
        while left < right:
            current_sum = array[i] + array[left] + array[right]
            if current_sum == target_sum:
                result.append([array[i], array[left], array[right]])
                left += 1
                right -= 1
            elif current_sum < target_sum:
                left += 1
            else:
                right -= 1

    return result


if __name__ == "__main__":
    assert three_number_sum([12, 3, 1, 2, -6, 5, -8, 6], 0) == [
        [-8, 2, 6],
        [-8, 3, 5],
        [-6, 1, 5],
    ]
    assert three_number_sum([1, 2, 3], 100) == []
    print("Barcha testlar o'tdi.")