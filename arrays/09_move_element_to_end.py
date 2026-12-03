"""
Savol:
Berilgan array ichidagi `toMove` sonlarining barchasini array oxiriga ko'chiring.
Qo'shimcha massiv ishlatilmasin va `toMove` dan boshqa sonlarning tartibi saqlansin.

Javob / G'oya:
Masalani qo'shimcha xotirasiz O(n) vaqtda ikki bosqichda yechamiz:
1. `toMove` bo'lmagan sonlarni o'z tartibida array boshiga terib chiqamiz.
2. Qolgan bo'sh/eski kataklarni `toMove` bilan to'ldiramiz.

Kod qanday ishlaydi:
- `i` ro'yxatni boshidan oxirigacha ko'rib chiqadi.
- `write` keyingi `toMove` bo'lmagan son qaysi indeksga yozilishini ko'rsatadi.
- `array[i] != toMove` bo'lsa, qiymat `array[write]` ga yoziladi va `write` 1 ga oshadi.
- Birinchi sikl tugagach, `write` dan `len(array)` gacha bo'lgan joylarga `toMove` yozib chiqiladi.
"""

def moveElementToEnd(array, toMove):
    write = 0

    for i in range(len(array)):
        if array[i] != toMove:
            array[write] = array[i]
            write += 1

    for i in range(write, len(array)):
        array[i] = toMove

    return array


if __name__ == '__main__':
    assert moveElementToEnd([2, 1, 2, 2, 2, 3, 4, 2], 2) == [1, 3, 4, 2, 2, 2, 2, 2]
    assert moveElementToEnd([1, 2, 3], 2) == [1, 3, 2]
    assert moveElementToEnd([2, 2, 2], 2) == [2, 2, 2]
    assert moveElementToEnd([1, 3, 4], 2) == [1, 3, 4]
    assert moveElementToEnd([], 2) == []
    print("Barcha testlar o'tdi")
